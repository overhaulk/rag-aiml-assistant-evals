# RAG AIML Assistant With Evals

Retrieval-augmented generation project that builds an AI/ML knowledge assistant over personal project notes, learning notes, and roadmap documents.

## Overview

This project builds a RAG-style assistant over AI/ML documents. The current free version focuses on the core retrieval system: document loading, chunking, embeddings, FAISS vector search, source retrieval, and evaluation without requiring a paid LLM API.

The project is designed to be upgraded later with OpenAI, Gemini, or another LLM for answer generation.

## Notebook

- [RAG AIML Assistant Colab notebook](notebooks/rag_aiml_assistant_evals_colab.ipynb)

## Knowledge Base

The starter knowledge base includes six Markdown documents:

- `deepfake_detector_notes.md`
- `road_damage_project_readme.md`
- `mlops_errors_and_fixes.md`
- `pytorch_learning_notes.md`
- `aiml_roadmap.md`
- `resume_project_notes.md`

These files are included in [knowledge_base](knowledge_base).

## Methods

- Markdown/PDF/text document ingestion
- Text cleaning and chunking
- Sentence-transformer embeddings
- FAISS vector search
- Source-based retrieval
- Retrieval hit-rate evaluation
- Context keyword scoring
- Saved index and metadata artifacts

## Results

Initial retrieval evaluation:

| Metric | Value |
|---|---:|
| Number of documents | 6 |
| Number of chunks | 19 |
| Retrieval hit rate | 1.0000 |
| Context keyword score | 0.6667 |

## Why This Project Matters

Many chatbots only send prompts to an LLM. This project shows the engineering behind retrieval-augmented systems: preparing documents, indexing knowledge, retrieving relevant context, and measuring retrieval quality.

## Current Scope

The current version is API-free and focuses on retrieval. This avoids paid API dependency while still demonstrating the core RAG pipeline.

## Future LLM Upgrade

When API credits are available, add:

- Grounded answer generation
- Structured JSON outputs
- Citation-based responses
- LLM-as-judge evaluation
- Reranking
- Gradio or Streamlit UI

## Limitations

- Starter knowledge base is small.
- The current version evaluates retrieved context, not generated answers.
- No paid LLM API is used in the free version.
- Retrieval quality should be retested as the dataset grows.

## Tech Stack

- Python
- sentence-transformers
- FAISS
- pandas
- NumPy
- pypdf
- Google Colab

## Resume Bullet

Built a RAG-based AI/ML knowledge assistant over personal project documentation using sentence-transformer embeddings, FAISS vector search, document chunking, source retrieval, retrieval hit-rate evaluation, and context keyword scoring.

## License

Code and original notes are released under the MIT License.
