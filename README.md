# AI Whiteboard Academy: Code

Code for the **AI Whiteboard Academy** YouTube series: learning to become an AI Engineer,
step by step, with real code you can run yourself.

- **YouTube:** [@AIWhiteboardAcademy](https://www.youtube.com/@AIWhiteboardAcademy)
- **Playlist:** AI Engineer Roadmap (watch the episodes in order)

I'm a software engineer with 13 years of experience, learning AI engineering in public.
Each episode has its own folder here, with the exact code shown in the video.

## Episodes

| # | Episode | Code | Video |
|---|---------|------|-------|
| 1 | How to become an AI Engineer: prerequisites and roadmap | [ep01-roadmap](episodes/ep01-roadmap) | [Watch](https://youtu.be/2_BV0mLJ_bw) |
| 2 | Tokens: how a model reads your text | [ep02-tokens](episodes/ep02-tokens) | [Part 1: Tokens explained](https://youtu.be/_6AaKOj4wmc) · [Part 2: Counting tokens in Python](https://youtu.be/l6i1ZY6rbEo) |
| 3 | Embeddings: turning text into numbers | Coming soon | |

New episodes are added as they are published. The full plan has 6 phases:
foundation, production RAG, frameworks and APIs, agents, production deployment, and advanced topics.

## Quick start

You need **Python 3.11 or newer**, **Git**, and an **OpenAI API key** (for episodes that call a model).

**1. Clone the repository**

```bash
git clone https://github.com/traduce/ai-learning.git
cd ai-learning
```

**2. Create and activate a virtual environment**

Windows (PowerShell):

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

macOS / Linux:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

**3. Install the packages**

```bash
pip install -r requirements.txt
```

**4. Add your API key** (only needed for episodes that call a model)

Copy `.env.example` to a new file named `.env`, then put your key in it:

```
OPENAI_API_KEY=your-key-here
```

**5. Run an episode's code**

```bash
python episodes/ep02-tokens/token_counter.py
```

## Keep your API key safe

- Never put your API key in code, a screenshot or a video.
- Keep it only in `.env`. This repo's `.gitignore` already stops `.env` from being committed.
- Set a monthly spending limit in your OpenAI account.
- If a key is ever exposed, delete it in your OpenAI account and create a new one right away.

## Repository layout

```
ai-learning/
├── episodes/
│   ├── ep01-roadmap/      # Episode 1: prerequisites and setup checklist
│   └── ep02-tokens/       # Episode 2: counting tokens with tiktoken
├── .env.example           # template for your API key (copy to .env)
├── .gitignore
├── requirements.txt       # packages used across episodes
└── README.md
```

## Earlier work

My earlier learning project (RAG from scratch, a 30-question evaluation set, citations) is in
[traduce/ai-learning-demo](https://github.com/traduce/ai-learning-demo), with its full history.

## Questions

Leave a comment on the video. I read every comment, and it helps me plan the next episodes.
