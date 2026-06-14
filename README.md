# 😊 Sentiment Analysis using Machine Learning

A Sentiment Analysis web application that predicts whether a given text expresses a Positive or Negative sentiment.

## Features

* Real-time sentiment prediction
* Machine Learning based classification
* FastAPI backend
* HTML/CSS/JavaScript frontend
* Uses NLP techniques with TF-IDF Vectorization
* Logistic Regression classifier

---

## Technologies Used

### Machine Learning

* Python
* Scikit-Learn
* TF-IDF Vectorizer
* Logistic Regression

### Backend

* FastAPI
* Uvicorn

### Frontend

* HTML
* CSS
* JavaScript

### Dataset

* Sentiment140 Dataset

---

## Project Structure

Sentiment-Analysis/

├── backend/

│   ├── app.py

│   ├── sentiment_model.pkl

│   ├── vectorizer.pkl

│   └── requirements.txt

│

├── frontend/

│   └── index.html

│

└── README.md

---

## Installation

### Clone Repository

git clone <repository-url>

cd Sentiment-Analysis

---

### Install Dependencies

cd backend

pip install -r requirements.txt

---

### Run Backend

uvicorn app:app --reload

Backend URL:

http://127.0.0.1:8000

---

### Run Frontend

Open:

frontend/index.html

in your browser.

---

## API Endpoint

POST /predict

Request:

{
"text":"I love this movie"
}

Response:

{
"sentiment":"Positive"
}

---

## Example Predictions

Input:

I love this product.

Output:

Positive

---

Input:

This is the worst experience ever.

Output:

Negative

---

## Future Enhancements

* Neutral sentiment detection
* Emotion Analysis
* Database integration
* User authentication
* Deployment on Render
* React Frontend
* Deep Learning models (LSTM, BERT)

---

## Author

Anna Aiswarya

B.Tech CSE (AIML)

SRM Institute of Science and Technology
