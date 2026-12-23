FROM python:3.12-slim

WORKDIR /app
RUN pip install uv

COPY pyproject.toml uv.lock README.md ./
COPY src ./src
COPY docs ./docs
RUN uv sync --locked --no-dev

EXPOSE 8000
CMD ["uv", "run", "--no-sync", "uvicorn", "supermarket_rag_system.api:app", "--host", "0.0.0.0", "--port", "8000"]