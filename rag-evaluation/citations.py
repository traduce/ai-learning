import re
from dotenv import load_dotenv
from client import initialize_openai_client
from embedding import create_embedding
from vector_store import get_collection

TOP_K = 3
IDK = "I don't know"

SYSTEM_PROMPT = (
    "Answer using only the numbered context passages. "
    "After every sentence, cite the passage(s) it came from, like[1] or [1][3]. "
    "Only citie passage numbers that exist. "
    f"If the context contains nothing relevant, reply exactly: {IDK}"
)


def retrieve(client, collection, question):
    embedding = create_embedding(client, question)[0]
    results = collection.query(query_embeddings=[embedding], n_results=TOP_K)
    return [
        {
            "number": i + 1,
            "text": doc,
            "source": meta["source"],
            "chunk_id": meta["chunk_id"],
        }
        for i, (doc, meta) in enumerate(
            zip(results["documents"][0], results["metadatas"][0])
        )
    ]


def ask(client, question, context):
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        temperature=0,
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": f"Context:\n{context}\n\nQuestion: {question}"},
        ],
    )
    return response.choices[0].message.content.strip()


def ask1(client, question, context):
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        temperature=0,
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": f"Context:\n{context}\n\nQuestion: {question}"},
        ],
    )
    return response.choices[0].message.content.strip()


def build_context(chunks):
    return "\n\n".join(f"[{c['number']}] {c['text']}" for c in chunks)


def check_citation(answer, chunks):
    sentences = [s for s in re.split(r"(?<=[.!?])\s+", answer) if s.strip()]
    uncited = [s for s in sentences if not re.search(r"\[\d+\]",s) and IDK.lower() not in s.lower()]
    if uncited:
        print("WARNING: sentences without a citation: ",uncited)
    citied = sorted({int(n) for n in re.findall(r"\[(\d+)\]", answer)})
    valid_numbers = {c["number"] for c in chunks}
    invalid = [n for n in citied if n not in valid_numbers]
    return citied, invalid


def main():
       
    load_dotenv(override=True)
    client = initialize_openai_client()
    collection = get_collection()

    questions = [
        "What is Apache Kafka?",
        "What is Python dictionary, and where are JWTs usually sent when calling REST APPs?",
        "What is the capital of France?",
    ]

    for question in questions:
        chunks = retrieve(client, collection, question)
        answer = ask(client, question, build_context(chunks))
        cited, invalid = check_citation(answer, chunks)

        print("=" * 70)
        print("Question: ", question)
        print("Answer: ",answer)

        if answer.strip().rstrip().lower() == IDK.lower():
            print("Sources: none (no answer)")
        elif not cited:
            print("WARNING: answer has no citations")
        else:
            print("Sources:")
            for c in chunks:
                if c["number"] in cited:
                    print(f" [{c['number']}] {c['source']},  chunk {c['chunk_id']}")
            if invalid:
                print("WARNING: cities passages that don't exist:", invalid)            

if __name__ == "__main__":
    main()
