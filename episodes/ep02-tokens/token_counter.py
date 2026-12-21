"""Episode 2: Counting tokens in Python (the code from the video).

Run from the repository root:
    python episodes/ep02-tokens/token_counter.py
"""

import os

import tiktoken
from dotenv import load_dotenv
from openai import OpenAI

# Get the tokenizer that matches the model
encoding = tiktoken.encoding_for_model("gpt-4o")

text = "Kubernetes containerization"
tokens = encoding.encode(text)
print("Token Length: ",len(tokens)) 
print([encoding.decode([t]) for t in tokens])

# After a real API call, OpenAI reports exact usage:
load_dotenv()

api_key = os.getenv("OPENAI_API_KEY")


if not api_key:
    raise ValueError("OPENAI_API_KEY environment variable is not set.")

if os.getenv("OPENAI_API_KEY"):
    client = OpenAI()
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": text}],
    )
    print(response.usage)   # prompt_tokens, completion_tokens, total_tokens
else:
    print("Add OPENAI_API_KEY to your .env file to see real usage from an API call.")

print("RESPONSE: ", response.usage)
