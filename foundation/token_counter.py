import tiktoken

text = """
Python is a high-level, interpreted programming language.
Python support lists, dictionaries, sets, and tuples.
"""
encoding = tiktoken.encoding_for_model("gpt-4o")
tokens = encoding.encode(text)
token_count = len(tokens)
print("TEXT:", text)
print(f"Token count: {token_count}")
print(f"Tokens: {tokens}")

# show each token as text
pieces = [encoding.decode([token]) for token in tokens]
print(f"Token pieces: {pieces}")

# Compare words, characters, and tokens
words = len(text.split())
print(f"Words: {words}", f"Characters: {len(text)}", f"Tokens: {token_count}")  
print(f"Token per word ratio: {token_count / words:.2f}")

samples = {
    "english": "Python supports lists, dictionaries, sets, and tuples.",
    "code": "def add(a, b): return a + b",
    "numbers": "2026-12-12 3.14159 1000000",
    "long word": "Kubernetes containerization",
}

for name, s in samples.items():
    n = len(encoding.encode(s))
    print(f"{name: <10} {n} tokens, {n/len(s.split()):.2f} per word")