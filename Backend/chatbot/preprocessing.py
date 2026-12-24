
import re
import nltk

from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize

# Load English stopwords
stop_words = set(stopwords.words("english"))

def preprocess_text(text):

    # Convert text to lowercase
    text = text.lower()

    # Remove punctuation and special characters
    text = re.sub(r'[^a-zA-Z\s]', '', text)

    # Split text into individual words
    words = word_tokenize(text)

    # Remove unnecessary common words
    words = [
        word for word in words
        if word not in stop_words
    ]

    # Join words back into a sentence
    return " ".join(words)


# Testing
question = "What are the University Opening Hours?"

result = preprocess_text(question)

print(result)
