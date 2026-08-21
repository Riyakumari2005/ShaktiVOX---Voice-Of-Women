from dotenv import load_dotenv
import os
load_dotenv(os.path.join(os.path.dirname(__file__), '..', '.env'))
from flask import Flask
from flask_cors import CORS

# 🔥 IMPORT BLUEPRINTS
from routes.sos import sos_bp
from routes.report import report_bp
from routes.register import register_bp

# 🔥 ML API (IMPORTANT)
from ml_api import ml_bp

app = Flask(__name__)

# ✅ CORS FIX (important for frontend)
CORS(app)

# 🔥 REGISTER ALL ROUTES
app.register_blueprint(ml_bp, url_prefix="/")   # <-- VERY IMPORTANT
app.register_blueprint(sos_bp)
app.register_blueprint(report_bp)
app.register_blueprint(register_bp)

# ✅ TEST ROUTE
@app.route("/")
def home():
    return {"message": "🚀 Backend running successfully"}

# 🔥 DEBUG: SHOW ALL ROUTES
print("\n📌 AVAILABLE ROUTES:")
for rule in app.url_map.iter_rules():
    print(rule)

if __name__ == "__main__":
    app.run(debug=True)
