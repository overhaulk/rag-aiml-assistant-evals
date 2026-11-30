"""Chunk public notes and search them using a reproducible TF-IDF baseline."""

from collections import Counter
from dataclasses import dataclass
from math import log, sqrt
from pathlib import Path
import re


def tokens(text):
    return re.findall(r"[a-z0-9]+", text.lower())


@dataclass(frozen=True)
class Chunk:
    source: str
    paragraph: int
    text: str


@dataclass(frozen=True)
class Hit:
    chunk: Chunk
    score: float


def load_chunks(root):
    chunks = []
    for path in sorted(Path(root).glob("*.md")):
        paragraphs = re.split(r"\n\s*\n", path.read_text(encoding="utf-8").strip())
        for number, paragraph in enumerate(paragraphs, 1):
            if paragraph.strip() and not paragraph.lstrip().startswith("#"):
                chunks.append(Chunk(path.name, number, paragraph.strip()))
    if not chunks:
        raise ValueError("The corpus must contain at least one Markdown paragraph.")
    return chunks


class LexicalIndex:
    def __init__(self, chunks):
        self.chunks = tuple(chunks)
        counts = Counter(term for chunk in self.chunks for term in set(tokens(chunk.text)))
        self.weights = {term: log((1 + len(self.chunks)) / (1 + count)) + 1 for term, count in counts.items()}
        self.vectors = tuple(self._vector(chunk.text) for chunk in self.chunks)

    def _vector(self, text):
        values = {term: count * self.weights[term] for term, count in Counter(tokens(text)).items()
                  if term in self.weights}
        magnitude = sqrt(sum(value * value for value in values.values()))
        return {term: value / magnitude for term, value in values.items()}

    def search(self, question, top_k=3):
        if not question.strip() or not 1 <= top_k <= 20:
            raise ValueError("Provide a question and top_k between 1 and 20.")
        query = self._vector(question)
        scored = [(sum(weight * vector.get(term, 0) for term, weight in query.items()), index)
                  for index, vector in enumerate(self.vectors)]
        ranked = sorted(scored, key=lambda result: (-result[0], result[1]))
        return [Hit(self.chunks[index], score) for score, index in ranked[:top_k] if score > 0]


class DenseIndex:
    """Optional notebook-style MiniLM/FAISS retrieval with the same result contract."""

    def __init__(self, chunks):
        import faiss
        from sentence_transformers import SentenceTransformer

        self.chunks = tuple(chunks)
        self.model = SentenceTransformer("sentence-transformers/all-MiniLM-L6-v2",
                                         revision="c9745ed1d9f207416be6d2e6f8de32d1f16199bf", device="cpu")
        vectors = self.model.encode([item.text for item in self.chunks],
                                    normalize_embeddings=True, convert_to_numpy=True).astype("float32")
        self.index = faiss.IndexFlatIP(vectors.shape[1])
        self.index.add(vectors)

    def search(self, question, top_k=3):
        if not question.strip() or not 1 <= top_k <= 20:
            raise ValueError("Provide a question and top_k between 1 and 20.")
        query = self.model.encode([question], normalize_embeddings=True, convert_to_numpy=True).astype("float32")
        scores, ids = self.index.search(query, min(top_k, len(self.chunks)))
        return [Hit(self.chunks[int(index)], float(score)) for score, index in zip(scores[0], ids[0]) if index >= 0]
