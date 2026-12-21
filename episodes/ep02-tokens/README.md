# Episode 2: Tokens, how a model reads your text

**Videos:**
- Part 1, Tokens explained: https://youtu.be/_6AaKOj4wmc
- Part 2, Counting tokens in Python: https://youtu.be/l6i1ZY6rbEo (this folder's code)

Language models don't read words. They read **tokens**: small pieces of text.
This folder has the code from the "Counting tokens in Python" part of the video.

## Run it

From the repository root, with your virtual environment active:

```bash
pip install -r requirements.txt
python episodes/ep02-tokens/token_counter.py
```

## What the code does

1. Gets the tokenizer that matches the model: `tiktoken.encoding_for_model("gpt-4o")`
2. Encodes `"Kubernetes containerization"` into tokens
3. Prints the token count (4)
4. Decodes each token back to text, so you can see the pieces
5. Makes one small API call and prints `response.usage`: prompt tokens, completion tokens and total tokens

Steps 1–4 run on your computer and don't need an API key. The first run downloads the tokenizer data, so it needs an internet connection.
Step 5 needs `OPENAI_API_KEY` in your `.env` file. Without it, the script skips the call and tells you.

**Previous:** [Episode 1: Roadmap](../ep01-roadmap)
