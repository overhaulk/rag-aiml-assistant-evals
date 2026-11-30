FROM python:3.12-slim
WORKDIR /app
COPY pyproject.toml README.md ./
COPY src ./src
RUN pip install --no-cache-dir ".[api]"
COPY knowledge_base ./knowledge_base
USER 10001
EXPOSE 8000
CMD ["uvicorn", "aiml_retrieval.api:create_app", "--factory", "--host", "0.0.0.0", "--port", "8000"]
