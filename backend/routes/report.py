
from flask import Blueprint, request, jsonify
from database import get_db_connection
from datetime import datetime
import uuid

# Import AI severity predictor
from ai.predict_severity import predict_severity

report_bp = Blueprint("report", __name__)

@report_bp.route("/api/report", methods=["POST"])
def create_report():
    try:
        data = request.get_json()

        # Get data from request
        issue_type = data.get("issue_type")
        description = data.get("description")
        location = data.get("location")

        # Validation
        if not issue_type or not description or not location:
            return jsonify({
                "error": "issue_type, description, and location are required"
            }), 400

        # Auto-generated fields
        case_id = "CASE-" + str(uuid.uuid4())[:8]
        status = "Submitted"
        created_at = datetime.now()

        # -----------------------------
        # AI Severity Prediction
        # -----------------------------
        ai_result = predict_severity(description)
        severity = ai_result["final_prediction"]
        ml_prediction = ai_result["ml_prediction"]

        # Connect to DB
        conn = get_db_connection()
        cursor = conn.cursor()

        # Insert query
        query = """
        INSERT INTO reports (case_id, issue_type, description, location, severity, status, created_at)
        VALUES (%s, %s, %s, %s, %s, %s, %s)
        """
        values = (case_id, issue_type, description, location, severity, status, created_at)

        cursor.execute(query, values)
        conn.commit()

        cursor.close()
        conn.close()

        return jsonify({
            "message": "Report submitted successfully",
            "case_id": case_id,
            "status": status,
            "ml_prediction": ml_prediction,
            "final_severity": severity
        }), 201

    except Exception as e:
        return jsonify({
            "error": str(e)
        }), 500