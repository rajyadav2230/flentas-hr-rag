import re

def clean_text(text):
    text = re.sub(r"\.{3,}", "", text)
    text = re.sub(r"\n\s*\n", "\n", text)
    return text.strip()

def chunk_text(text: str, chunk_size: int = 1000, overlap: int = 200):
    chunks = []
    start = 0

    while start < len(text):
        end = start + chunk_size
        chunk = text[start:end]
        chunks.append(chunk)
        start += chunk_size - overlap

    return chunks

