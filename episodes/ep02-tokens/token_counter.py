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
print(len(tokens))                              # 4
print([encoding.decode([t]) for t in tokens])  # the pieces

# After a real API call, OpenAI reports exact usage:
load_dotenv()
if os.getenv("OPENAI_API_KEY"):
    client = OpenAI()
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": text}],
    )
    print(response.usage)   # prompt_tokens, completion_tokens, total_tokens
else:
    print("Add OPENAI_API_KEY to your .env file to see real usage from an API call.")
