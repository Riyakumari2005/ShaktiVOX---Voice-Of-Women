import pandas as pd
import os
import joblib

from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import classification_report, accuracy_score

# -----------------------------
# 1. Project Base Path
# -----------------------------
BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "../../"))

DATA_PATH = os.path.join(BASE_DIR, "dataset", "processed", "severity_dataset.csv")
MODEL_DIR = os.path.join(BASE_DIR, "backend", "ai")

# -----------------------------
# 2. Load Dataset
# -----------------------------
df = pd.read_csv(DATA_PATH)

print("✅ Dataset loaded successfully!")
print("Shape:", df.shape)
print("\nSeverity Distribution:")
print(df["Severity"].value_counts())

# -----------------------------
# 3. Features and Labels
# -----------------------------
X = df["Description"].astype(str)
y = df["Severity"]

# -----------------------------
# 4. Train-Test Split
# -----------------------------
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)

# -----------------------------
# 5. TF-IDF Vectorization
# -----------------------------
vectorizer = TfidfVectorizer(
    stop_words="english",
    max_features=5000,
    ngram_range=(1, 2)
)

X_train_tfidf = vectorizer.fit_transform(X_train)
X_test_tfidf = vectorizer.transform(X_test)

# -----------------------------
# 6. Train Model
# -----------------------------
model = LogisticRegression(max_iter=1000)
model.fit(X_train_tfidf, y_train)

# -----------------------------
# 7. Predictions
# -----------------------------
y_pred = model.predict(X_test_tfidf)

# -----------------------------
# 8. Evaluation
# -----------------------------
accuracy = accuracy_score(y_test, y_pred)

print("\n🎯 Model Accuracy:")
print(f"{accuracy * 100:.2f}%")

print("\n📊 Classification Report:")
print(classification_report(y_test, y_pred))

# -----------------------------
# 9. Save Model and Vectorizer
# -----------------------------
model_path = os.path.join(MODEL_DIR, "severity_model.pkl")
vectorizer_path = os.path.join(MODEL_DIR, "vectorizer.pkl")

joblib.dump(model, model_path)
joblib.dump(vectorizer, vectorizer_path)

print("\n💾 Model saved successfully!")
print("Model path:", model_path)
print("Vectorizer path:", vectorizer_path)