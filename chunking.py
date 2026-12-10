from pdf_reader import extract_text

def create_chunks(text, chunk_size=500, overlap=50):

    chunks = []
    start = 0

    while start < len(text):

        end = start + chunk_size

        chunk = text[start:end]

        chunks.append(chunk)

        start = end - overlap

    return chunks

if __name__ == "__main__":

    pdf_path = "uploads/Aashish_Python_AIML_Intern.pdf"

    text = extract_text(pdf_path)

    chunks = create_chunks(
        text,
        chunk_size = 500,
        overlap = 50
    )

    for i, chunk in enumerate(chunks):

        print(f"\n---chunk{i + 1}---")

        print(chunk)

    print("\nTotal chunks:", len(chunks))