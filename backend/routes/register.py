
from flask import Blueprint, request, jsonify
import mysql.connector
import os

register_bp = Blueprint('register_bp', __name__)

def get_db():
    return mysql.connector.connect(
        host=os.environ.get("DB_HOST", "localhost"),
        user=os.environ.get("DB_USER"),
        password=os.environ.get("DB_PASSWORD"),
        database=os.environ.get("DB_NAME", "shaktivox_db")
    )

@register_bp.route('/api/register', methods=['POST'])
def register():
    data = request.get_json()

    print("🔥 REGISTER DATA:", data)

    name = data.get("name")
    email = data.get("email")
    phone = data.get("phone")
    contact_phone = data.get("contact_phone")

    # ✅ VALIDATION
    if not name or not email or not phone or not contact_phone:
        return jsonify({"message": "All fields are required"}), 400

    try:
        conn = get_db()
        cursor = conn.cursor(dictionary=True)

        # 🔥 CHECK DUPLICATE USER
        cursor.execute("SELECT * FROM users WHERE name=%s", (name,))
        existing_user = cursor.fetchone()

        if existing_user:
            return jsonify({"message": "User already exists"}), 400

        # 🔥 INSERT USER
        cursor.execute("""
            INSERT INTO users (name, email, phone, contact_phone)
            VALUES (%s, %s, %s, %s)
        """, (
            name,
            email,
            phone,
            contact_phone
        ))

        conn.commit()

        cursor.close()
        conn.close()

        return jsonify({
            "message": "Registration successful"
        }), 201

    except Exception as e:
        print("❌ ERROR:", e)
        return jsonify({"error": str(e)}), 500
    
@register_bp.route('/api/login', methods=['POST'])
def login():
    data = request.get_json()

    name = data.get("name")

    if not name:
        return jsonify({"message": "Name required"}), 400

    try:
        conn = get_db()
        cursor = conn.cursor(dictionary=True)

        cursor.execute(
            "SELECT * FROM users WHERE name=%s",
            (name,)
        )
        user = cursor.fetchone()

        cursor.close()
        conn.close()

        if not user:
            return jsonify({"message": "User not found"}), 404

        return jsonify({
            "message": "Login successful",
            "user": user
        })

    except Exception as e:
        return jsonify({"error": str(e)}), 500
