from app.services.ingestion import (
    collection,
    embedding_model
)


def retrieve_documents(query, top_k=3):
    """Retrieve the most relevant document chunks."""

    query_embedding = embedding_model.encode(
        [query]
    ).tolist()

    results = collection.query(
        query_embeddings=query_embedding,
        n_results=top_k,
        include=["documents", "metadatas", "distances"]
    )

    retrieved_chunks = []

    if not results["documents"]:
        return retrieved_chunks

    for document, metadata, distance in zip(
        results["documents"][0],
        results["metadatas"][0],
        results["distances"][0]
    ):
        retrieved_chunks.append({
            "text": document,
            "filename": metadata["filename"],
            "page": metadata["page"],
            "distance": distance
        })

    return retrieved_chunks


def build_context(chunks):
    """Build context from retrieved document chunks."""

    return "\n\n".join(
        f"Source: {chunk['filename']}, "
        f"Page: {chunk['page']}\n"
        f"{chunk['text']}"
        for chunk in chunks
    )