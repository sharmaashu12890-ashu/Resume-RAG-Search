
from flask import Flask, render_template, request
import os
from werkzeug.utils import secure_filename

app = Flask(__name__)

UPLOAD_FOLDER = "uploads"

app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/upload", methods=["POST"])
def upload_resume():

    if "resume" not in request.files:
        return render_template(
            "index.html",
            message="No file selected"
        )

    file = request.files["resume"]

    if file.filename == "":
        return render_template(
            "index.html",
            message="Please select a file"
        )

    if not file.filename.lower().endswith(".pdf"):
        return render_template(
            "index.html",
            message="Only PDF files are allowed"
        )

    filename = secure_filename(file.filename)

    os.makedirs(UPLOAD_FOLDER, exist_ok=True)

    file_path = os.path.join(
        UPLOAD_FOLDER,
        filename
    )

    file.save(file_path)

    return render_template(
        "index.html",
        message="Resume uploaded successfully!"
    )


if __name__ == "__main__":
    app.run(debug=True)