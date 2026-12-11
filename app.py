from flask import Flask, render_template, request
from rag_pipeline import get_resume_answer

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/ask", methods=["POST"])
def ask_question():

    query = request.form.get("question")
    answer = ""

    if query:
        answer = get_resume_answer(query)

    return render_template(
        "index.html",
        question=query,
        answer=answer
    )

if __name__ == "__main__":
    app.run(debug=True)