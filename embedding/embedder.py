from sentence_transformers import SentenceTransformer


# Load the embedding model once
model = SentenceTransformer("all-MiniLM-L6-v2")


def generate_embeddings(chunks):
    """
    Generate embeddings for text chunks.

    Args:
        chunks (list): List of chunk dictionaries.

    Returns:
        list: List of chunk dictionaries with embeddings.
    """

    embedded_chunks = []

    for chunk in chunks:
        embedding = model.encode(
            chunk["text"],
            convert_to_numpy=True
        )

        embedded_chunks.append({
            "text": chunk["text"],
            "embedding": embedding,
            "page": chunk["page"],
            "source": chunk["source"]
        })

    return embedded_chunks