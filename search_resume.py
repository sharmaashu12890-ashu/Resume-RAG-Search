import faiss
import pickle
import numpy as np
import os

from sentence_transformers import SentenceTransformer

model = SentenceTransformer("all-MiniLM-L6-v2")

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

INDEX_PATH = os.path.join(
    BASE_DIR,
    "vector_store",
    "resume.index"
)

index = faiss.read_index(INDEX_PATH)

CHUNKS_PATH = os.path.join(
    BASE_DIR,
    "vector_store",
    "chunks.pkl"
)

with open(CHUNKS_PATH, "rb") as file:
    chunks = pickle.load(file)

query = input("Ask something about the resume: ")

query_embedding = model.encode(
    [query],
    convert_to_numpy=True
)

query_embedding = np.asarray(
    query_embedding,
    dtype="float32"
)

faiss.normalize_L2(query_embedding)

k = min(3, index.ntotal)

scores, indices = index.search(query_embedding, k)

print("\nRelevant Resume Information:\n")

for i, idx in enumerate(indices[0]):
    if idx != -1:
        print(f"Result {i + 1}")
        print("Similarity Score:", scores[0][i])
        print("Text:", chunks[idx])
        print("-" * 50)