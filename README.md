# CosmeticIQ – AI-Powered Cosmetic Product Review Sentiment Analysis

## About the Project

CosmeticIQ is a machine learning-based web application that analyzes customer reviews of cosmetic products and classifies them as **positive** or **negative**.

The application uses Natural Language Processing (NLP), TF-IDF vectorization and Logistic Regression to understand review text and predict customer sentiment.

It also provides a web interface for submitting product reviews and stores review details and predictions in MongoDB.

## Features

- Predicts positive or negative sentiment from cosmetic product reviews.
- Uses TF-IDF for text feature extraction.
- Uses Logistic Regression for sentiment classification.
- Accepts product reviews and ratings.
- Stores product and review information in MongoDB.
- Provides a frontend for submitting reviews and viewing predictions.
- Uses Flask REST APIs to connect the frontend and backend.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Backend and ML development |
| Scikit-learn | Machine learning |
| TF-IDF | Text vectorization |
| Logistic Regression | Sentiment classification |
| Flask | REST API |
| MongoDB | Database |
| PyMongo | MongoDB connectivity |
| HTML, CSS, JavaScript | Frontend |
| Joblib | Saving and loading the trained model |

## Model Performance

- Algorithm: Logistic Regression
- Feature extraction: TF-IDF
- Dataset: 294 cosmetic product reviews
- Positive reviews: 148
- Negative reviews: 146
- Test accuracy: **89.83%**

The accuracy is measured on the test split of the prepared dataset.

## Project Structure

```text
CosmeticIQ/
├── backend/
│   ├── database/
│   │   ├── db.py
│   │   └── insert_product.py
│   ├── routes/
│   │   └── review_prediction.py
│   └── app.py
├── data/
│   ├── reviews.csv
│   ├── real_reviews.csv
│   └── add_reviews.py
├── frontend/
│   ├── index.html
│   ├── style.css
│   └── script.js
├── ml/
│   ├── sentiment_model.py
│   ├── preprocess.py
│   ├── evaluate_model.py
│   └── other ML utilities
├── models/
│   └── sentiment_model.pkl
├── .gitignore
└── README.md
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/Shehnaz99/CosmeticIQ.git
cd CosmeticIQ
```

### 2. Create a virtual environment

```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install Flask flask-cors pymongo scikit-learn pandas joblib
```

### 4. Start MongoDB

Make sure MongoDB is installed and running locally.

On Ubuntu:

```bash
sudo systemctl start mongod
```

### 5. Start the Flask backend

From the project root:

```bash
python -m backend.app
```

The backend runs at:

```text
http://127.0.0.1:5000
```

### 6. Start the frontend

Open `frontend/index.html` using VS Code Live Server or another local web server.

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Checks the API |
| GET | `/products` | Retrieves available cosmetic products |
| POST | `/predict` | Predicts review sentiment and saves the review |

### Example prediction request

```json
{
  "product": "Hydrating Face Moisturizer",
  "review": "This moisturizer makes my skin soft and hydrated.",
  "rating": 5
}
```

### Example response

```json
{
  "review": "This moisturizer makes my skin soft and hydrated.",
  "rating": 5,
  "predicted_sentiment": "positive",
  "message": "Review saved successfully!"
}
```

## Database

MongoDB database: `cosmeticiq`

Collections:

- `products` – Stores cosmetic product information.
- `reviews` – Stores review text, rating, product reference and predicted sentiment.

## Future Improvements

- Expand the dataset with more real-world cosmetic reviews.
- Support more sentiment categories.
- Add product-wise sentiment analytics.
- Improve model performance using larger datasets.
- Deploy the application online.

## Author

**Shehnaz**

GitHub: [Shehnaz99](https://github.com/Shehnaz99)

---

*CosmeticIQ – Discover Beauty Through Intelligence.*
