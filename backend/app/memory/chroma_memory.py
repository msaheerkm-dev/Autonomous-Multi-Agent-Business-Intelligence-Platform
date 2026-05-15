import chromadb
from app.core.config import CHROMA_PATH

client = chromadb.PersistentClient(path=CHROMA_PATH)

collection = client.get_or_create_collection("memory")


def store(text, id):
    collection.add(documents=[text], ids=[id])


def search(query):
    return collection.query(query_texts=[query], n_results=3)