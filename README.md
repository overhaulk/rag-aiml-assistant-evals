# Source-linked retrieval for AI/ML notes

A source-linked retrieval service for six short public AI/ML notes. It ranks passages and returns the source and paragraph number so a reviewer can inspect where each result came from. The project evaluates retrieval separately from answer generation.

[Interactive evaluation](https://overhaulk.github.io/rag-aiml-assistant-evals/) · [CI](https://github.com/overhaulk/rag-aiml-assistant-evals/actions) · [Releases](https://github.com/overhaulk/rag-aiml-assistant-evals/releases) · [Evaluation notes](EVALUATION.md)

## Run it

Python 3.11 or later. Run the commands from the checkout root:

```bash
python -m pip install -e ".[api,test]"
aiml-retrieval --top-k 3 query "What does MLflow experiment tracking record?"
aiml-retrieval evaluate
python -m unittest discover -s tests -v
uvicorn aiml_retrieval.api:create_app --factory
```

Use [OpenAPI docs](http://127.0.0.1:8000/docs) or call `POST /retrieve` with `{"query":"FAISS cosine similarity","top_k":3}`. The API returns passages, similarity scores, and source references.

### Docker

```bash
docker build -t aiml-retrieval .
docker run --rm -p 127.0.0.1:8000:8000 aiml-retrieval
```

GitHub Actions runs tests, reproduces the checked-in evaluation, and smoke-tests the container. GitHub Pages serves the recorded evaluation explorer.

## Evaluation

The [public corpus](knowledge_base/) has six documents and 12 passages. The [benchmark](evaluation/questions.json) contains 12 manually labeled questions, including paraphrases. The default API uses a TF-IDF cosine baseline that runs offline without model weights. The optional MiniLM/FAISS backend preserves the dense retrieval approach from the original notebook.

| Lexical baseline | Value |
| --- | ---: |
| Hit rate@3 | 10 / 12 (0.8333) |
| Mean reciprocal rank@3 | 0.7917 |
| Mean context keyword coverage | 0.7500 |

See [recorded per-question output](evaluation/lexical-top3.json), including misses, and [evaluation notes](EVALUATION.md). The evaluation is small, uses manually written labels, and measures passage retrieval. The project currently has no answer-generation stage.

## Project structure

- [`src/aiml_retrieval`](src/aiml_retrieval/) contains the index, benchmark CLI, and FastAPI service.
- [`tests`](tests/) checks ranking, abstention, and API validation.
- [`knowledge_base`](knowledge_base/) and [`evaluation`](evaluation/) contain the public benchmark inputs and recorded output.
- [Original Colab notebook](rag_aiml_assistant_evals_colab.ipynb) preserves the earlier experiment.

Next evaluation priorities are a larger question set, retrieval comparison on the same labels, and a separate grounded-answer benchmark. The code and public notes use the [MIT license](LICENSE). The optional MiniLM weights have their own [model license](https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2).

Codex assisted with packaging, API implementation, regression tests and documentation. The benchmark scores passage retrieval. It does not evaluate generated answers.
