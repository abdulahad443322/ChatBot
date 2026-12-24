
import json

from sklearn.feature_extraction.text import TfidfVectorizer

from Backend.chatbot.preprocessing import preprocess_text


# Load FAQ dataset
with open("questions.json", "r") as file:
    faqs = json.load(file)


# Extract and preprocess questions
questions = [
    preprocess_text(faq["question"])
    for faq in faqs
]


# Create TF-IDF vectorizer
vectorizer = TfidfVectorizer()

# Convert questions into numerical vectors
tfidf_matrix = vectorizer.fit_transform(questions)


# Display results
print("Vocabulary:")
print(vectorizer.get_feature_names_out())

print("\nTF-IDF Matrix:")
print(tfidf_matrix.toarray())
