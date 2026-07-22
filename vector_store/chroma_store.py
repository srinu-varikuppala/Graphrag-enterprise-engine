from config import CHROMA_DB_PATH
import chromadb

client = chromadb.PersistentClient(
    path=str(CHROMA_DB_PATH)
)



from chromadb.config import Settings


def store_embeddings(embedded_chunks):
    """
    Store embeddings in ChromaDB.

    Args:
        embedded_chunks (list): List of chunks with embeddings.
    """

    #client = chromadb.PersistentClient(path="chroma_db")

    collection = client.get_or_create_collection(
        name="documents"
    )

    for index, chunk in enumerate(embedded_chunks):

        collection.add(
            ids=[str(index)],
            embeddings=[chunk["embedding"].tolist()],
            documents=[chunk["text"]],
            metadatas=[
                {
                    "page": chunk["page"],
                    "source": chunk["source"]
                }
            ]
        )

    print("Embeddings stored successfully!")