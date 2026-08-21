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

# -----------------------------
# 3. Danger keywords
# -----------------------------
medium_keywords = [
    "follow", "followed", "following",
    "stare", "stared", "staring",
    "whistle", "whistled",
    "comment", "comments",
    "harass", "harassing",
    "drunk"
]

high_keywords = [
    "touch", "touched", "grab", "grabbed",
    "grope", "groped", "assault", "attacked",
    "blocked", "force", "forced",
    "pinched", "breast", "hand", "body"
]

danger_context = [
    "night", "alone", "isolated", "dark",
    "empty road", "deserted", "bus stand", "metro station"
]

# -----------------------------
# 4. Severity order helper
# -----------------------------
severity_order = {
    "Low": 1,
    "Medium": 2,
    "High": 3
}

reverse_order = {
    1: "Low",
    2: "Medium",
    3: "High"
}

# -----------------------------
# 5. Main prediction function
# -----------------------------
def predict_severity(text):
    """
    Predict severity using:
    1. ML model
    2. Rule-based escalation
    """
    text_lower = text.lower()

    # Step 1: ML prediction
    X = vectorizer.transform([text])
    ml_prediction = model.predict(X)[0]

    final_score = severity_order[ml_prediction]

    # Step 2: Rule-based escalation
    if any(word in text_lower for word in medium_keywords):
        final_score = max(final_score, 2)

    if any(word in text_lower for word in high_keywords):
        final_score = max(final_score, 3)

    # If medium-risk + danger context together → High
    if (
        any(word in text_lower for word in medium_keywords)
        and any(ctx in text_lower for ctx in danger_context)
    ):
        final_score = max(final_score, 3)

    final_prediction = reverse_order[final_score]

    return {
        "ml_prediction": ml_prediction,
        "final_prediction": final_prediction
    }

# -----------------------------
# 6. Test block
# -----------------------------
if __name__ == "__main__":
    sample_texts = [
        "A man touched me in a crowded metro station",
        "Some boys were passing comments and whistling",
        "An unknown man was following me at night near the bus stand",
        "A person stared at me continuously in the market",
        "Someone grabbed my hand and blocked my way"
    ]

    for text in sample_texts:
        result = predict_severity(text)
        print(f"\n📝 Complaint: {text}")
        print(f"🤖 ML Prediction: {result['ml_prediction']}")
        print(f"🚨 Final Prediction: {result['final_prediction']}")
        print("-" * 60)