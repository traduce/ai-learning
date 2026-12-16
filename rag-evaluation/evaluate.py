"""
RAG evaluation: retrieval Recall@3, answer faithfulness and no-context handling.

Run from the project root, after rag.py has built the vector store:
    python rag-evaluation/evaluate.py

Metrics
  Recall@3      share of answerable questions where the top 3 retrieved chunks
                contain the labeled evidence (right source + keywords)
  Faithfulness  share of answers whose every claim is supported by the retrieved
                context, judged by an LLM ("LLM-as-a-judge")
  No-context    share of unrelated questions answered with "I don't know"

Results are printed and saved to results/eval_<timestamp>.json and .csv.
"""

import csv
import json
import time
from datetime import datetime
from pathlib import Path

from dotenv import load_dotenv

from client import initialize_openai_client
from embedding import create_embedding
from evaluation_dataset import evaluation_cases
from vector_store import get_collection

TOP_K = 3
ANSWER_MODEL = "gpt-4o-mini"
JUDGE_MODEL = "gpt-4o-mini"
IDK = "I don't know"

ANSWER_SYSTEM_PROMPT = (
    "You answer questions using ONLY the provided context. "
    f"If the answer is not in the context, reply exactly: {IDK}."
)

JUDGE_SYSTEM_PROMPT = (
    "You check whether an answer is faithful to a context. "
    "An answer is faithful if every claim it makes is supported by the context. "
    "Ignore whether the answer is complete; only check that nothing is made up. "
    'Reply with JSON only: {"faithful": true or false, "reason": "one short sentence"}'
)


def normalize(text):
    """Lowercase and collapse whitespace so keyword matching is reliable."""
    return " ".join(text.lower().split())


def retrieve(collection, client, question, top_k=TOP_K):
    """Embed the question and return the top_k chunks with source and distance."""
    question_embedding = create_embedding(client, [question])[0]
    results = collection.query(
        query_embeddings=[question_embedding],
        n_results=top_k,
        include=["documents", "metadatas", "distances"],
    )
    return [
        {"text": doc, "source": meta.get("source"), "chunk_id": meta.get("chunk_id"), "distance": dist}
        for doc, meta, dist in zip(
            results["documents"][0], results["metadatas"][0], results["distances"][0]
        )
    ]


def evidence_found(expected, chunks):
    """True if every expected evidence item appears in one of the retrieved chunks."""
    for item in expected:
        keywords = [normalize(k) for k in item["keywords"]]
        if not any(
            chunk["source"] == item["source"] and all(k in normalize(chunk["text"]) for k in keywords)
            for chunk in chunks
        ):
            return False
    return True


def generate_answer(client, question, chunks):
    """Answer the question using only the retrieved chunks."""
    context = "\n\n".join(f"[Source: {c['source']}]\n{c['text']}" for c in chunks)
    response = client.chat.completions.create(
        model=ANSWER_MODEL,
        temperature=0,
        messages=[
            {"role": "system", "content": ANSWER_SYSTEM_PROMPT},
            {"role": "user", "content": f"Context:\n{context}\n\nQuestion: {question}"},
        ],
    )
    return response.choices[0].message.content.strip(), context


def is_idk(answer):
    return normalize(IDK) in normalize(answer.replace("’", "'"))


def judge_faithfulness(client, context, answer):
    """Ask an LLM whether the answer is supported by the context."""
    if is_idk(answer):
        return True, "Abstained, so it makes no unsupported claims."
    response = client.chat.completions.create(
        model=JUDGE_MODEL,
        temperature=0,
        response_format={"type": "json_object"},
        messages=[
            {"role": "system", "content": JUDGE_SYSTEM_PROMPT},
            {"role": "user", "content": f"Context:\n{context}\n\nAnswer:\n{answer}"},
        ],
    )
    try:
        verdict = json.loads(response.choices[0].message.content)
        return bool(verdict.get("faithful")), str(verdict.get("reason", ""))
    except (json.JSONDecodeError, TypeError):
        return False, "Judge did not return valid JSON."


def evaluate():
    load_dotenv(override=True)
    client = initialize_openai_client()
    collection = get_collection()

    rows = []
    for case in evaluation_cases:
        start = time.perf_counter()
        chunks = retrieve(collection, client, case["question"])
        answer, context = generate_answer(client, case["question"], chunks)
        faithful, reason = judge_faithfulness(client, context, answer)
        seconds = time.perf_counter() - start

        answerable = case["category"] != "unrelated"
        row = {
            "id": case["id"],
            "category": case["category"],
            "question": case["question"],
            "retrieved": ", ".join(f"{c['source']}#{c['chunk_id']} ({c['distance']:.3f})" for c in chunks),
            "top_distance": round(chunks[0]["distance"], 4) if chunks else None,
            # Retrieval is only scored for answerable questions
            "retrieval_hit": evidence_found(case["expected"], chunks) if answerable else None,
            "answer": answer,
            "abstained": is_idk(answer),
            "faithful": faithful,
            "judge_reason": reason,
            # Unrelated questions pass if the system says "I don't know"
            "no_context_correct": is_idk(answer) if not answerable else None,
            "seconds": round(seconds, 2),
        }
        rows.append(row)

        status = []
        if answerable:
            status.append("HIT " if row["retrieval_hit"] else "MISS")
        else:
            status.append("IDK " if row["no_context_correct"] else "ANSWERED")
        status.append("faithful" if faithful else "UNFAITHFUL")
        print(f"[{case['id']}] {' | '.join(status):<22} {case['question']}")

    print_summary(rows)
    save_results(rows)


def rate(values):
    values = [v for v in values if v is not None]
    return (sum(values) / len(values), sum(values), len(values)) if values else (0.0, 0, 0)


def print_summary(rows):
    answerable = [r for r in rows if r["category"] != "unrelated"]
    recall, hits, n_ans = rate([r["retrieval_hit"] for r in answerable])
    faith, n_faith, _ = rate([r["faithful"] for r in answerable])
    no_ctx, n_idk, n_unrel = rate([r["no_context_correct"] for r in rows])
    wrong_abstain = sum(1 for r in answerable if r["abstained"])
    avg_seconds = sum(r["seconds"] for r in rows) / len(rows)

    print("=" * 70)
    print(f"Recall@{TOP_K}:            {recall:.0%}  ({hits}/{n_ans} answerable questions)")
    print(f"Faithfulness:         {faith:.0%}  ({n_faith}/{n_ans} answers supported by context)")
    print(f"No-context handling:  {no_ctx:.0%}  ({n_idk}/{n_unrel} unrelated questions answered '{IDK}')")
    print(f"Wrong 'I don't know': {wrong_abstain} answerable question(s)")
    print(f"Avg time per question: {avg_seconds:.2f}s (retrieve + answer + judge)")

    misses = [r for r in answerable if not r["retrieval_hit"]]
    if misses:
        print("\nRetrieval misses to investigate:")
        for r in misses:
            print(f"  [{r['id']}] {r['question']}\n        retrieved: {r['retrieved']}")
    unfaithful = [r for r in rows if not r["faithful"]]
    if unfaithful:
        print("\nUnfaithful answers to investigate:")
        for r in unfaithful:
            print(f"  [{r['id']}] {r['judge_reason']}")


def save_results(rows):
    out_dir = Path("results")
    out_dir.mkdir(exist_ok=True)
    stamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    json_path = out_dir / f"eval_{stamp}.json"
    csv_path = out_dir / f"eval_{stamp}.csv"
    json_path.write_text(json.dumps(rows, indent=2), encoding="utf-8")
    with csv_path.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        writer.writeheader()
        writer.writerows(rows)
    print(f"\nSaved {json_path} and {csv_path}")


if __name__ == "__main__":
    evaluate()
