import pymupdf

def extract_text(pdf_path):
    text = ""

    with pymupdf.open(pdf_path) as pdf:

        for page in pdf:

            page_text = page.get_text()

            text += page_text + "\n"

    return text 

if __name__ == "__main__":

    pdf_path = "uploads/Aashish_Python_AIML_Intern.pdf"

    extracted_text = extract_text(pdf_path)

    print("Resume Text:")
    print(extracted_text)