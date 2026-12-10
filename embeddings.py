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

embeddings = model.encode(chunks)

print("Total Chunks:", len(chunks))

print("Embeddings Shape:", embeddings.shape)

print("\nFrist Chunk:")
print(chunks[0])

print("\nFrist Chunk Embedding:")
print(embeddings[0])

print("\nFrist 5 vector values:")
print(embeddings[0][:5])