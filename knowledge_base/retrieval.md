# Retrieval systems

A retrieval system chunks documents, embeds the chunks, and searches for context relevant to a question. FAISS supports similarity search over vectors. Unit-normalized vectors can be compared with an inner product for cosine similarity.

Source identifiers and paragraph numbers let a reader trace a retrieved excerpt back to its document. A high retrieval score measures useful context and does not establish the factual accuracy of a generated answer.
