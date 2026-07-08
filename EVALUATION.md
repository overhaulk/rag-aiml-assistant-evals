# Evaluation Notes

## Metrics

| Metric | Value |
|---|---:|
| Number of documents | 6 |
| Number of chunks | 19 |
| Retrieval hit rate | 1.0000 |
| Context keyword score | 0.6667 |

## Retrieval Hit Rate

Retrieval hit rate checks whether the retrieved sources match the expected source hint for each evaluation question.

Example:

```text
Question: What is experiment tracking?
Expected source hint: mlops
```

If the retrieved source includes the expected hint, the retrieval is counted as a hit.

## Context Keyword Score

Context keyword score checks whether the retrieved chunks contain expected keywords.

Example:

```text
Question: What is experiment tracking?
Expected keywords: metrics, parameters, artifacts
```

This metric does not require a paid LLM API. It evaluates whether retrieval brings useful context into the prompt window.

## Next Evaluation Upgrades

- Expand from starter questions to 30-50 questions.
- Add answer generation once API credits are available.
- Add LLM-as-judge evaluation.
- Track retrieval quality as the knowledge base grows.
