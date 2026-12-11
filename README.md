# Resume RAG Search 🔍

A Resume-based Question Answering System built using **Retrieval-Augmented Generation (RAG)**, Python, Flask, FAISS, and Groq LLM.

This project allows users to ask questions about a resume and get relevant, context-based answers using AI.

## 🚀 Project Overview

Resume RAG Search is an AI-powered application that retrieves relevant information from an uploaded resume and generates natural language answers to user questions.

Instead of sending the entire resume to an LLM, the system uses chunking and semantic search to retrieve only the relevant information.

## ✨ Key Features

- Upload and process PDF resumes.
- Extract text from PDF files.
- Split resume text into smaller chunks.
- Generate text embeddings using Sentence Transformers.
- Store and search embeddings using FAISS.
- Retrieve relevant resume information based on user queries.
- Generate natural language answers using Groq LLM.
- Simple web interface built with Flask, HTML, CSS, and Jinja2.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| Flask | Web application framework |
| Jinja2 | Dynamic HTML templates |
| PyMuPDF | PDF text extraction |
| Sentence Transformers | Text embeddings |
| FAISS | Vector similarity search |
| NumPy | Numerical operations |
| Groq LLM | Natural language answer generation |
| HTML & CSS | Frontend development |

## ⚙️ How It Works

The project follows a Retrieval-Augmented Generation (RAG) workflow.

1. **PDF Upload:** The user uploads a resume in PDF format.
2. **Text Extraction:** Text is extracted from the PDF using PyMuPDF.
3. **Chunking:** The extracted text is divided into smaller chunks to make information retrieval more efficient.
4. **Embedding Generation:** Sentence Transformer (`all-MiniLM-L6-v2`) converts text chunks into numerical vectors.
5. **Vector Storage:** FAISS stores the embeddings and enables similarity-based searching.
6. **Question Retrieval:** When a user asks a question, the system retrieves the most relevant resume chunks.
7. **Answer Generation:** The retrieved context is sent to Groq LLM to generate a relevant answer.
8. **Answer Display:** Flask and Jinja2 display the generated answer on the webpage.

## 📂 Project Structure

```text
Resume-RAG-Search/
│
├── app.py
├── rag_pipeline.py
├── pdf_reader.py
├── chunking.py
│
├── templates/
│   └── index.html
│
├── static/
│   └── style.css
│
├── uploads/
│
├── vector_store/
│
├── requirements.txt
├── .env
├── .gitignore
└── README.md
```

## 💻 Installation and Setup

### 1. Clone the Repository

```bash
git clone <your-github-repository-url>
```

### 2. Navigate to the Project Folder

```bash
cd Resume-RAG-Search
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

### 4. Activate Virtual Environment

For Windows:

```bash
venv\Scripts\activate
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

### 6. Configure Environment Variables

Create a `.env` file in the project directory.

```env
GROQ_API_KEY=your_groq_api_key
```

Replace `your_groq_api_key` with your actual Groq API key.

### 7. Run the Application

```bash
python app.py
```

Open your browser and visit:

```text
http://127.0.0.1:5000/
```

## 🧠 What I Learned

- Understanding Retrieval-Augmented Generation (RAG).
- Working with PDF text extraction.
- Understanding text chunking and overlapping.
- Generating embeddings using Sentence Transformers.
- Performing vector similarity search using FAISS.
- Integrating Groq LLM into a Python application.
- Building backend applications using Flask.
- Working with Jinja2 templates.
- Connecting frontend and backend functionality.

## 🔮 Future Improvements

- Support multiple resume uploads.
- Improve retrieval accuracy.
- Add conversation history.
- Improve the user interface.
- Add resume comparison functionality.

## 👩‍💻 Author

**Ashish**

Python | Flask | AI/ML | Generative AI | RAG
