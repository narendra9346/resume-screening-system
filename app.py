from flask import Flask, render_template, request
import os
import pdfplumber

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

app = Flask(__name__)

UPLOAD_FOLDER = "resumes"
app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER

os.makedirs(UPLOAD_FOLDER, exist_ok=True)


def extract_text_from_pdf(pdf_path):
    text = ""

    try:
        with pdfplumber.open(pdf_path) as pdf:
            for page in pdf.pages:
                page_text = page.extract_text()

                if page_text:
                    text += page_text + " "

    except Exception as e:
        print("PDF Error:", e)

    return text


@app.route("/", methods=["GET", "POST"])
def index():

    results = []

    if request.method == "POST":

        job_description = request.form["job_description"]

        print("\n===== JOB DESCRIPTION =====")
        print(job_description)
        print("===========================\n")

        uploaded_files = request.files.getlist("resumes")

        resume_texts = []
        resume_names = []

        for file in uploaded_files:

            if file.filename == "":
                continue

            filepath = os.path.join(
                app.config["UPLOAD_FOLDER"],
                file.filename
            )

            file.save(filepath)

            resume_text = extract_text_from_pdf(filepath)

            print(f"\n===== {file.filename} =====")
            print("Extracted Characters:", len(resume_text))
            print(resume_text[:1000])
            print("===========================\n")

            if resume_text.strip():
                resume_texts.append(resume_text)
                resume_names.append(file.filename)

        if len(resume_texts) > 0:

            documents = [job_description] + resume_texts

            vectorizer = TfidfVectorizer(
                stop_words="english"
            )

            tfidf_matrix = vectorizer.fit_transform(
                documents
            )

            job_vector = tfidf_matrix[0]

            similarity_scores = cosine_similarity(
                job_vector,
                tfidf_matrix[1:]
            )[0]

            print("Similarity Scores:")
            print(similarity_scores)

            for name, score in zip(
                resume_names,
                similarity_scores
            ):

                results.append({
                    "resume": name,
                    "score": round(score * 100, 2)
                })

            results = sorted(
                results,
                key=lambda x: x["score"],
                reverse=True
            )

            for rank, candidate in enumerate(
                results,
                start=1
            ):
                candidate["rank"] = rank

    return render_template(
        "index.html",
        results=results
    )


if __name__ == "__main__":
    app.run(debug=True)