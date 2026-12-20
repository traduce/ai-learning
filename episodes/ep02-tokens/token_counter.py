"""Episode 2: count tokens the way GPT-4o sees them.

Run from the repository root:
    python episodes/ep02-tokens/token_counter.py

No API key needed: tiktoken counts tokens on your own computer.
"""
import tiktoken

# The same text I used in the video
text = """
Python is a high-level, interpreted programming language.
Python support lists, dictionaries, sets, and tuples.
"""

# Get the tokenizer that matches the model
encoding = tiktoken.encoding_for_model("gpt-4o")

tokens = encoding.encode(text)
token_count = len(tokens)
print("TEXT:", text)
print(f"Token count: {token_count}")
print(f"Token IDs: {tokens}")

# Decode each token back to text to see how the text was split
pieces = [encoding.decode([token]) for token in tokens]
print(f"Token pieces: {pieces}")

# Compare words, characters and tokens
words = len(text.split())
print(f"Words: {words}  Characters: {len(text)}  Tokens: {token_count}")
print(f"Tokens per word: {token_count / words:.2f}")

# Different kinds of text use different numbers of tokens
samples = {
    "english": "Python supports lists, dictionaries, sets, and tuples.",
    "code": "def add(a, b): return a + b",
    "numbers": "2026-12-12 3.14159 1000000",
    "long word": "Kubernetes containerization",
}

print()
for name, sample in samples.items():
    n = len(encoding.encode(sample))
    print(f"{name:<10} {n:>3} tokens, {n / len(sample.split()):.2f} per word")
