# Retrieval Evaluation

The public v0.1 evaluation ranks paragraphs from six bundled notes. Each of 12 questions has one labeled source and a list of expected context keywords. The checked-in run uses TF-IDF cosine search at top three.

| Metric | Definition |
| --- | --- |
| Hit rate | Fraction of questions with the labeled source in the returned passages. |
| Mean reciprocal rank | Average inverse rank of the first passage from the labeled source. A miss contributes zero. |
| Keyword coverage | Fraction of expected keyword terms present in retrieved context, averaged across questions. |

```bash
aiml-retrieval evaluate
python -m pip install -e ".[dense]"
aiml-retrieval --retriever dense evaluate
```

The dense option downloads the pinned MiniLM model on first use. The checked-in results describe the lexical baseline. Results and their misses are browseable in [the experiment JSON](evaluation/lexical-top3.json).

The earlier Colab evaluation reported 1.0 retrieval hit rate and 0.6667 context keyword score on three questions at top five, with a different corpus that was loaded from Google Drive. Those figures are historical. The public benchmark uses a redesigned corpus and question set, so the two runs cannot measure a quality change. Neither benchmark measures accuracy of generated answers.
