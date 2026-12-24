# FAQ Chatbot

A web-based FAQ chatbot that answers user questions by matching them with predefined frequently asked questions using **TF-IDF and Cosine Similarity**.

The project uses React for the frontend and Django for the backend.

## Technologies Used

### Frontend
- React.js
- CSS
- JavaScript

### Backend
- Python
- Django
- NLTK
- Scikit-learn
- TF-IDF
- Cosine Similarity

## Project Structure

```text
FAQ_Chatbot/
│
├── Backend/
│   ├── api/
│   ├── chatbot/
│   ├── config/
│   ├── faq_data.json
│   ├── manage.py
│   └── requirements.txt
│
├── Frontend/
│   ├── public/
│   ├── src/
│   ├── package.json
│   └── package-lock.json
│
├── .gitignore
└── README.md
```

## How It Works

1. FAQ questions and answers are stored in a JSON file.
2. NLTK preprocesses the questions by removing unnecessary text elements.
3. TF-IDF converts FAQ questions into numerical vectors.
4. When a user submits a question, it goes through the same preprocessing and vectorization process.
5. Cosine Similarity compares the submitted question with stored FAQ questions.
6. The chatbot returns the answer associated with the closest match if its similarity score meets the configured threshold.

## Installation and Setup

### 1. Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd FAQ_Chatbot
```

### 2. Backend Setup

```bash
cd Backend

python -m venv venv
```

Activate the virtual environment:

**Windows:**
```bash
venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the Django server:

```bash
python manage.py runserver
```

Backend API:

```text
http://127.0.0.1:8000/api/chat/
```

### 3. Frontend Setup

Open another terminal:

```bash
cd Frontend

npm install
npm run dev
```

Open the frontend URL displayed in your terminal, usually:

```text
http://localhost:5173
```

## API Endpoint

**Chat API**

- Endpoint: `/api/chat/`
- Method: `POST`
- Content-Type: `application/json`

Request:

```json
{
    "question": "What are the university opening hours?"
}
```

Example response:

```json
{
    "answer": "The university is open from 9 AM to 5 PM.",
    "matched_question": "What are the university opening hours?",
    "similarity": 1.0
}
```

## Current Features

- FAQ-based question answering
- Text preprocessing using NLTK
- TF-IDF vectorization
- Cosine Similarity matching
- Similarity threshold for answer selection
- Django JSON API
- React chat interface
- Floating chatbot widget
- Automatic scrolling to the latest message

## Future Improvements

- Expand the FAQ dataset
- Improve question matching accuracy
- Add more flexible FAQ management
- Improve chatbot response handling
- Deploy the application online

## Author

Developed as a learning project using React, Django, and Python-based text processing.
