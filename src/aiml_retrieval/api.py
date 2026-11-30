"""Serve source-linked retrieval over the public demo corpus."""

from dataclasses import asdict
import os
from pathlib import Path

from fastapi import FastAPI
from pydantic import BaseModel, Field, field_validator

from .retrieval import LexicalIndex, load_chunks


class SearchRequest(BaseModel):
    query: str = Field(min_length=1, max_length=1000)
    top_k: int = Field(default=3, ge=1, le=20)

    @field_validator("query")
    @classmethod
    def nonblank_query(cls, value):
        if not value.strip():
            raise ValueError("Query cannot be blank.")
        return value


def create_app(corpus=None):
    index = LexicalIndex(load_chunks(corpus or Path(os.getenv("AIML_CORPUS", "knowledge_base"))))
    app = FastAPI(title="AIML Retrieval API", version="0.1.0")

    @app.get("/health")
    def health():
        return {"status": "ok", "chunks": len(index.chunks), "retriever": "lexical"}

    @app.post("/retrieve")
    def retrieve(request: SearchRequest):
        return {"results": [asdict(hit) for hit in index.search(request.query, request.top_k)]}

    return app
