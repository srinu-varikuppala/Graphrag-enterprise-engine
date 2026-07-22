from config import CHROMA_DB_PATH
import chromadb

client = chromadb.PersistentClient(
    path=str(CHROMA_DB_PATH)
)


import chromadb
from sentence_transformers import SentenceTransformer


# Load embedding model once
model = SentenceTransformer("all-MiniLM-L6-v2")


# Connect to ChromaDB
#client = chromadb.PersistentClient(path="chroma_db")

collection = client.get_collection("documents")


def retrieve_documents(query, top_k=3):
    """
    Retrieve the most relevant document chunks.

    Args:
        query (str): User question.
        top_k (int): Number of chunks to retrieve.

    Returns:
        list: Retrieved document chunks.
    """

    query_embedding = model.encode(
        query,
        convert_to_numpy=True
    )

    results = collection.query(
        query_embeddings=[query_embedding.tolist()],
        n_results=top_k
    )

    retrieved_chunks = []

    for document, metadata in zip(
        results["documents"][0],
        results["metadatas"][0]
    ):

        retrieved_chunks.append({
            "text": document,
            "page": metadata["page"],
            "source": metadata["source"]
        })

    return retrieved_chunks