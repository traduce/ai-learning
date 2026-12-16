import json
import os
from dotenv import load_dotenv
from openai import OpenAI
from pydantic import BaseModel, ValidationError

load_dotenv()
api_key = os.getenv("OPENAI_API_KEY")
if not api_key:
    raise ValueError("OPENAI_API_KEY environment variable is not set.")

client = OpenAI(api_key=api_key)

context = (
    "A Python list is an ordered and mutable collection. "
    "A Python dictionary stores data as key-value pairs."
)
question = "What is a Python list?"
#question = "What is the capital of France?"
system = "Answer ONLY from the context. If the answer is not in the context, set answer_found to false."


def call(label, **kwargs):
    response = client.chat.completions.create(
        model="gpt-4o-mini", temperature=0, **kwargs
    )
    text = response.choices[0].message.content
    print(f"\n== {label} \n {text}")
    return text


# 1. Just asking for JSON
raw = call(
    "1. Just ask",
    messages=[
        {
            "role": "system",
            "content": system + " Reply in JSON.",
        },  # JSON mode needs the word "JSON" in the prompt
        {"role": "user", "content": f"Context:\n{context}\n\nQuestion: {question}"},
    ],
)
try:
    print("1. Keys the model chose:", list(json.loads(raw).keys()))
except json.JSONDecodeError as e:
    print("X Not valid JSON:", e)


# 2 JSON mode: always valid JSON, but the fields are not guranteed
raw = call(
    "2. JSON mode",
    response_format={"type": "json_object"},
    messages=[
        {"role": "system", "content": system + " Reply in JSON."},
        {"role": "user", "content": f"Context:\n{context}\n\nQuestion: {question}"},
    ],
)

print("2. Keys the model chose: ", list(json.loads(raw).keys()))

# 3. Structured Outputs: JSON that must match your schema
schema = {
    "type": "object",
    "properties": {
        "answer": {"type": "string"},
        "answer_found": {"type": "boolean"},
        "source": {"type": "string", "enum": ["Python", "Java", "none"]},
    },
    "required": ["answer", "answer_found", "source"],
    "additionalProperties": False,
}


raw = call("3. Structured Outputs",messages=[
        {"role": "system", "content": system},
        {"role": "user", "content": f"Context:\n{context}\n\nQuestion: {question}"},
    ],
    response_format={"type": "json_schema",
                     "json_schema": {"name": "rag_answer", "strict": True, "schema": schema}})

# 4. Validate with Pydantic: trust, but verify
class RagAnswer(BaseModel):
    answer: str
    answer_found: bool
    source: str

result = RagAnswer.model_validate_json(raw)
print(f"\nValidate: answer_found = {result.answer_found}, source={result.source}")
print(f"Answer: {result.answer}")

#5. See Pydantic catch a bad response
try:
    RagAnswer.model_validate_json('{"answer": "A list is ordered.","answer_found":"maybe"}')
except ValidationError as e:
    print("\nPydantic caught a bad response:\n",e)