import os, faiss
from sentence_transformers import SentenceTransformer
from rag.retriever import dump_index_files

def collect_texts(root="docs"):
    docs = []
    for r,_,fs in os.walk(root):
        for f in fs:
            if f.endswith((".md",".txt",".py",".yml",".yaml")):
                with open(os.path.join(r,f), "r", encoding="utf-8") as h:
                    docs.append(h.read())
    return docs

def build():
    docs = collect_texts()
    model = SentenceTransformer("sentence-transformers/all-MiniLM-L6-v2")
    embs = model.encode(docs, convert_to_numpy=True, normalize_embeddings=True)
    idx = faiss.IndexFlatIP(embs.shape[1])
    idx.add(embs)
    dump_index_files(idx, docs)

if __name__ == "__main__":
    build()
