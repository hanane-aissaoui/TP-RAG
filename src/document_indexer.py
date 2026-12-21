
import os

from src.document_loader import load_document
from src.text_cleaner import clean_text
from src.chunking import split_text
from src.retrieval import index_chunks


DOCUMENTS_DIR = "data/documents"


def index_local_documents():

    if not os.path.exists(DOCUMENTS_DIR):
        return "Le dossier data/documents est introuvable."

    files = [
        file for file in os.listdir(DOCUMENTS_DIR)
        if file.lower().endswith((".pdf", ".docx"))
    ]

    if not files:
        return "Aucun document PDF ou DOCX trouvé."

    total_chunks = 0

    for filename in files:

        file_path = os.path.join(DOCUMENTS_DIR, filename)

        pages = load_document(file_path)

        for page_data in pages:

            text = clean_text(page_data["text"])

            if not text.strip():
                continue

            chunks = split_text(text)

            index_chunks(
                chunks,
                source=filename,
                page=page_data["page"]
            )

            total_chunks += len(chunks)

    return f"{len(files)} documents traités, {total_chunks} passages indexés."
