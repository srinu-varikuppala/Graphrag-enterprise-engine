from pathlib import Path
import fitz


def load_documents(folder_path):
    """
    Load all PDF files from a folder.

    Args:
        folder_path (str | Path): Path to the folder containing PDFs.

    Returns:
        list: List of document dictionaries.
    """

    folder_path = Path(folder_path)

    if not folder_path.exists():
        raise FileNotFoundError(f"Folder not found: {folder_path}")

    documents = []

    # Read every PDF in the folder
    for pdf_file in folder_path.glob("*.pdf"):

        with fitz.open(pdf_file) as pdf:

            for page_number, page in enumerate(pdf, start=1):

                text = page.get_text().strip()

                if not text:
                    continue

                documents.append({
                    "text": text,
                    "page": page_number,
                    "source": pdf_file.name
                })

    return documents