import os
import pickle
import faiss
import numpy as np

from sentence_transformers import SentenceTransformer
from pdf_reader import extract_text
from chunking import create_chunks

model = SentenceTransformer("all-MiniLM-L6-v2")

pdf_path = ("uploads/Aashish_Python_AIML_Intern.pdf")
text = extract_text(pdf_path)

chunks = create_chunks(
    text,
    chunk_size = 500,
    overlap = 50
)

embeddings = model.encode(chunks, convert_to_numpy = True)

embeddings = np.asarray(embeddings, dtype = "float32")

faiss.normalize_L2(embeddings)

dimension = embeddings.shape[1]

index = faiss.IndexFlatIP(dimension)

index.add(embeddings)

os.makedirs("vector_store", exist_ok=True)
faiss.write_index(index, "vector_store/resume.index")


with open("vector_store/chunks.pkl", "wb") as file:
    pickle.dump(chunks, file)

print("Vector store created successfully!")

print("Total vector store:", index.ntotal)

print("Embeddings dimension:", dimension)