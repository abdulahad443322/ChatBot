
import json
from pathlib import Path

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

from .preprocessing import preprocess_text


# Load FAQ dataset
BASE_DIR = Path(__file__).resolve().parent.parent

with open(BASE_DIR / "questions.json", "r", encoding="utf-8") as file:
    faqs = json.load(file)


# Prepare stored questions
questions = [
    preprocess_text(faq["question"])
    for faq in faqs
]


# Create TF-IDF vectors once
vectorizer = TfidfVectorizer()
tfidf_matrix = vectorizer.fit_transform(questions)


def get_answer(user_question):

    # Preprocess user question
    processed_question = preprocess_text(user_question)

    # Convert into TF-IDF vector
    user_vector = vectorizer.transform([processed_question])

    # Calculate similarity
    scores = cosine_similarity(user_vector, tfidf_matrix)[0]

    # Find best match
    best_index = scores.argmax()
    best_score = float(scores[best_index])

    # Apply threshold
    if best_score >= 0.4:
        return {
            "answer": faqs[best_index]["answer"],
            "matched_question": faqs[best_index]["question"],
            "similarity": round(best_score, 2)
        }

    return {
        "answer": "Sorry, I couldn't find a relevant answer.",
        "matched_question": None,
        "similarity": round(best_score, 2)
    }
