import os, pickle, faiss
from sentence_transformers import SentenceTransformer

IDX_PATH = "rag/faiss.index"
DOCS_PKL = "rag/docs.pkl"

def dump_index_files(index, docs):
    faiss.write_index(index, IDX_PATH)
    with open(DOCS_PKL,"wb") as f: pickle.dump(docs,f)

def load_index():
    index = faiss.read_index(IDX_PATH)
    with open(DOCS_PKL,"rb") as f: docs = pickle.load(f)
    return index, docs

def retrieve(query, k=5):
    index, docs = load_index()
    enc = SentenceTransformer("sentence-transformers/all-MiniLM-L6-v2")
    q = enc.encode([query], normalize_embeddings=True)
    D, I = index.search(q, k)
    return [docs[i] for i in I[0]]
