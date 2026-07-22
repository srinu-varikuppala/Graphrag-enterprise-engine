from langchain_text_splitters import RecursiveCharacterTextSplitter


def create_chunks(documents):
    """
    Split cleaned documents into smaller overlapping chunks.

    Args:
        documents (list): List of cleaned document dictionaries.

    Returns:
        list: List of chunk dictionaries.
    """

    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=500,
        chunk_overlap=100,
        separators=["\n\n", "\n", " ", ""]
    )

    chunks = []

    chunk_id = 1

    for document in documents:

        text_chunks = text_splitter.split_text(document["text"])

        for text_chunk in text_chunks:

            chunks.append({
                "chunk_id": chunk_id,
                "text": text_chunk,
                "page": document["page"],
                "source": document["source"]
            })

            chunk_id += 1

    return chunks