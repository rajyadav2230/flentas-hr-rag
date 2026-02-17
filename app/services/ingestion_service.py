import os
import uuid
from pinecone import Pinecone
from app.utils.chunking import chunk_text
from app.utils.pdf_loader import load_pdf
from dotenv import load_dotenv


load_dotenv()

PINECONE_API_KEY = os.getenv("PINECONE_API_KEY")
INDEX_NAME = "flentas-hr-kb"

pc = Pinecone(api_key=PINECONE_API_KEY)
index = pc.Index(INDEX_NAME)


def ingest_document(file_path: str):
    text = load_pdf(file_path)
    chunks = chunk_text(text)

    records = []

    for chunk in chunks:
        records.append({
            "id": str(uuid.uuid4()),
            "text": chunk,
            "source": file_path
        })

    # 🔥 Batch size limit fix (max 96)
    batch_size = 90

    for i in range(0, len(records), batch_size):
        batch = records[i:i+batch_size]

        index.upsert_records(
            namespace="hr-docs",
            records=batch
        )

    print(f"Ingested {len(records)} chunks from {file_path}")



    # 🔥 THIS is where upsert happens
    index.upsert_records(
    namespace="hr-docs",
    records=batch
)


