from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

def calculate_score(job_desc, resume_text):

    docs = [job_desc, resume_text]

    vectorizer = TfidfVectorizer()

    matrix = vectorizer.fit_transform(docs)

    score = cosine_similarity(
        matrix[0],
        matrix[1]
    )[0][0]

    return round(score * 100, 2)