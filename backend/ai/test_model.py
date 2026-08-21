import os
import joblib

# -----------------------------
# 1. Base path
# -----------------------------
BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "../../"))
MODEL_DIR = os.path.join(BASE_DIR, "backend", "ai")

# -----------------------------
# 2. Load model and vectorizer
# -----------------------------
model_path = os.path.join(MODEL_DIR, "severity_model.pkl")
vectorizer_path = os.path.join(MODEL_DIR, "vectorizer.pkl")

model = joblib.load(model_path)
vectorizer = joblib.load(vectorizer_path)

print("✅ Model and vectorizer loaded successfully!\n")

# -----------------------------
# 3. Test sentences
# -----------------------------
test_sentences = [
    "A man touched me in a crowded metro station",
    "Some boys were passing comments and whistling",
    "An unknown man was following me at night near the bus stand",
    "A person stared at me continuously in the market",
    "Someone grabbed my hand and blocked my way"
]

# -----------------------------
# 4. Predict severity
# -----------------------------
X_test = vectorizer.transform(test_sentences)
predictions = model.predict(X_test)

# -----------------------------
# 5. Show results
# -----------------------------
for sentence, pred in zip(test_sentences, predictions):
    print(f"📝 Complaint: {sentence}")
    print(f"⚠ Predicted Severity: {pred}")
    print("-" * 60)