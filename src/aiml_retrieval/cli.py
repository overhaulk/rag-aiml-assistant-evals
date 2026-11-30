"""Run retrieval or produce a JSON benchmark report."""

import argparse
from dataclasses import asdict
import json
from pathlib import Path
from statistics import mean

from .retrieval import DenseIndex, LexicalIndex, load_chunks, tokens


def evaluate(index, questions, top_k):
    rows = []
    for question in questions:
        hits = index.search(question["question"], top_k)
        sources = [hit.chunk.source for hit in hits]
        expected = question["source"]
        rank = next((rank for rank, source in enumerate(sources, 1) if source == expected), None)
        context = set(tokens(" ".join(hit.chunk.text for hit in hits)))
        keywords = question["keywords"]
        coverage = sum(set(tokens(keyword)) <= context for keyword in keywords) / len(keywords)
        rows.append({"question": question["question"], "expected_source": expected, "sources": sources,
                     "hit": rank is not None, "reciprocal_rank": 1 / rank if rank else 0,
                     "keyword_coverage": round(coverage, 6), "hits": [{"chunk": asdict(hit.chunk), "score": round(hit.score, 8)} for hit in hits]})
    return {"questions": len(rows), "top_k": top_k, "hit_rate": round(mean(row["hit"] for row in rows), 6),
            "mrr": round(mean(row["reciprocal_rank"] for row in rows), 6),
            "keyword_coverage": round(mean(row["keyword_coverage"] for row in rows), 6), "rows": rows}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--corpus", type=Path, default=Path("knowledge_base"))
    parser.add_argument("--top-k", type=int, default=3)
    parser.add_argument("--retriever", choices=("lexical", "dense"), default="lexical")
    modes = parser.add_subparsers(dest="mode", required=True)
    query = modes.add_parser("query")
    query.add_argument("question")
    benchmark = modes.add_parser("evaluate")
    benchmark.add_argument("--questions", type=Path, default=Path("evaluation/questions.json"))
    args = parser.parse_args()
    chunks = load_chunks(args.corpus)
    index = (LexicalIndex if args.retriever == "lexical" else DenseIndex)(chunks)
    if args.mode == "query":
        result = [asdict(hit) for hit in index.search(args.question, args.top_k)]
    else:
        questions = json.loads(args.questions.read_text(encoding="utf-8"))
        result = {"retriever": args.retriever, "sources": len({chunk.source for chunk in chunks}),
                  "chunks": len(chunks), **evaluate(index, questions, args.top_k)}
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
