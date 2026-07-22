import re


def clean_documents(documents):
    """
    Clean the text in each document.

    Args:
        documents (list): List of document dictionaries.

    Returns:
        list: List of cleaned document dictionaries.
    """

    cleaned_documents = []

    for document in documents:
        # Get the text
        text = document["text"]

        # Remove tabs
        text = text.replace("\t", " ")

        # Replace multiple newlines with a space
        text = re.sub(r"\n+", " ", text)

        # Replace multiple spaces with a single space
        text = re.sub(r"\s+", " ", text)

        # Remove leading and trailing whitespace
        text = text.strip()

        # Store the cleaned document
        cleaned_documents.append({
            "text": text,
            "page": document["page"],
            "source": document["source"]
        })

    return cleaned_documents