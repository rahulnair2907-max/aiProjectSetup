FROM python:3.12-slim
COPY --from=ghcr.io/astral-sh/uv:latest /uv /usr/local/bin/uv
WORKDIR /app
COPY pyproject.toml uv.lock* ./
RUN uv sync --no-dev --no-install-project
COPY src ./src
ENV PYTHONPATH=/app/src
CMD ["uv", "run", "--no-dev", "python", "-m", "app.hello"]
