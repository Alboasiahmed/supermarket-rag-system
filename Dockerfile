FROM python:3.12-slim

WORKDIR /app
RUN pip install uv

COPY pyproject.toml uv.lock README.md ./
COPY src ./src
COPY docs ./docs
RUN uv sync --locked --no-dev

# Save the search model in the image, so it isn't downloaded on the first question
RUN uv run --no-sync python -c "from sentence_transformers import SentenceTransformer; SentenceTransformer('sentence-transformers/all-MiniLM-L6-v2')"
ENV HF_HUB_OFFLINE=1

EXPOSE 8000
CMD ["uv", "run", "--no-sync", "uvicorn", "supermarket_rag_system.api:app", "--host", "0.0.0.0", "--port", "8000"]