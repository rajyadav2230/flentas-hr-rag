# scripts/ingest_documents.py

import os
from app.services.ingestion_service import ingest_document

DOCUMENT_FOLDER = "documents"


def ingest_all_documents():

    for file in os.listdir(DOCUMENT_FOLDER):
        if file.endswith(".pdf"):
            file_path = os.path.join(DOCUMENT_FOLDER, file)
            ingest_document(file_path)


if __name__ == "__main__":
    ingest_all_documents()
