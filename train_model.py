import pandas as pd
import os
import joblib

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline

# Load dataset
data = pd.read_csv("dataset/reviews.csv")

# Check dataset
data = data.dropna(subset=["review", "label"])

X = data["review"].astype(str)
y = data["label"].astype(int)

# Create AI model
model = Pipeline([
    ("tfidf", TfidfVectorizer()),
    ("classifier", LogisticRegression(max_iter=1000))
])

# Train model
model.fit(X, y)

# Save model
os.makedirs("model", exist_ok=True)
joblib.dump(model, "model/fake_review_model.pkl")

print("AI Model Training Completed!")
print("Model saved successfully!")