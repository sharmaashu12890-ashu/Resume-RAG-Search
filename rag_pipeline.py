
import faiss
import pickle
import numpy as np
import os

from sentence_transformers import SentenceTransformer
from llm import generate_answer

model = SentenceTransformer("all-MiniLM-L6-v2")

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

INDEX_PATH = os.path.join(
    BASE_DIR, "vector_store", "resume.index"
)

CHUNKS_PATH = os.path.join(
    BASE_DIR, "vector_store", "chunks.pkl"
)

index = faiss.read_index(INDEX_PATH)

with open(CHUNKS_PATH, "rb") as file:
    chunks = pickle.load(file)

def get_resume_answer(query):

    query_embedding = model.encode(
        [query],
        convert_to_numpy=True
    )

    query_embedding = np.asarray(
        query_embedding,
        dtype="float32"
    )

    faiss.normalize_L2(query_embedding)

    k = min(index.ntotal, len(chunks))

    scores, indices = index.search(
        query_embedding, k
    )

    retrieved_chunks = []

    for idx in indices[0]:
        if idx != -1:
            retrieved_chunks.append(chunks[idx])

    context = "\n\n".join(retrieved_chunks)

    answer = generate_answer(query, context)

    return answer