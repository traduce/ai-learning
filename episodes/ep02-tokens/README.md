# Episode 2: Tokens, how a model reads your text

**Video:** coming soon

Language models don't read words. They read **tokens**: small pieces of text.
Tokens decide what a call costs, how much text fits in the context window, and what the model can see.

## Run it

From the repository root, with your virtual environment active:

```bash
pip install -r requirements.txt
python episodes/ep02-tokens/token_counter.py
```

This script only counts tokens locally, so it **doesn't need an API key**.
The first run downloads the tokenizer data, so it needs an internet connection.

## What the script shows

- The token count for a short text, and the token IDs
- Each token decoded back to text, so you can see how the text was split
- Words vs. characters vs. tokens, and the tokens-per-word ratio
- How different kinds of text compare: English, code, numbers and long technical words

## My results (gpt-4o tokenizer)

| Text type | Words | Tokens | Tokens per word |
|-----------|-------|--------|-----------------|
| English sentence | 14 | 22 | 1.57 |
| Code | 7 | 10 | 1.43 |
| Long technical words | 2 | 4 | 2.00 |
| Numbers and dates | 3 | 15 | 5.00 |

For code, "words" means pieces split by spaces, so its per-word number is only rough.
Your numbers may differ slightly if the tokenizer changes.

## Key ideas

1. Models read tokens, not words. In English, 1 word is roughly 1.3 tokens.
2. Numbers, code and technical words use more tokens. Count, don't guess.
3. Use the tokenizer that matches your model: `tiktoken.encoding_for_model("gpt-4o")`.
4. Input and output share one context window, and chat history is resent on every call.
5. Cost = tokens × price. After a real API call, check `response.usage`.

**Previous:** [Episode 1: Roadmap](../ep01-roadmap)
