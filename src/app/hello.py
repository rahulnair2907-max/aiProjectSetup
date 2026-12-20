"""First call to an LLM. Run: uv run python -m app.hello"""

from app.llm import ask

if __name__ == "__main__":
    print(ask("In two sentences, what is retrieval-augmented generation?"))
