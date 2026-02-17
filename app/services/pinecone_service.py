from pinecone import Pinecone
import os
from dotenv import load_dotenv

load_dotenv()

PINECONE_API_KEY = os.getenv("PINECONE_API_KEY")
PINECONE_INDEX = os.getenv("PINECONE_INDEX", "flentas-hr-kb")

pc = Pinecone(api_key=PINECONE_API_KEY)
index = pc.Index(PINECONE_INDEX)


def search_documents(query: str, top_k: int = 8):

    response = index.search(
        namespace="hr-docs",
        query={
            "top_k": top_k,
            "inputs": {"text": query}
        }
    )

    hits = []
    max_score = 0

    if "result" in response and "hits" in response["result"]:
        for hit in response["result"]["hits"]:
            score = hit.get("_score", 0)
            max_score = max(max_score, score)
            hits.append(hit)

    return hits, max_score


