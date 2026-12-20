# AI project template

Starter for AI engineering projects: Python 3.11+, uv, ruff, pytest, Docker, GitHub Actions.

## Quick start

```bash
cp .env.example .env        # then add your API key
uv sync                     # install dependencies
uv run pytest               # run tests
uv run ruff check .         # lint
uv run python -m app.hello  # first LLM call
```

## Docker

```bash
docker build -t ai-project-template .
docker run --env-file .env ai-project-template
```

## How to use for a new project

Click "Use this template" on GitHub (Settings > Template repository), then replace the
README sections with: problem, demo, architecture, results, limitations.
