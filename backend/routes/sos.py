import os
from flask import Blueprint, request, jsonify
from database import get_db_connection
import uuid
import os
import base64
from twilio.rest import Client
import smtplib
from email.message import EmailMessage

sos_bp = Blueprint("sos", __name__)

ACCOUNT_SID = os.environ.get("TWILIO_ACCOUNT_SID")
AUTH_TOKEN = os.environ.get("TWILIO_AUTH_TOKEN")
TWILIO_NUMBER = os.environ.get("TWILIO_PHONE_NUMBER")

client = Client(ACCOUNT_SID, AUTH_TOKEN)

# 📞 CALL ALERT
def send_call_alert(number):
    try:
        client.calls.create(
            to=number,
            from_=TWILIO_NUMBER,
            twiml='''
                <Response>
                    <Say>Emergency alert! SOS triggered.</Say>
                </Response>
            '''
        )
        print("📞 Call Sent")
    except Exception as e:
        print("❌ Call Error:", e)

# 📲 SMS ALERT (WITH LOCATION)
def send_sms_alert(number, user_name, location):
    try:
        location_text = location if location else "Location not available"

        message = client.messages.create(
            body=f"""🚨 SOS ALERT!
{user_name} needs help!

📍 Location:
{location_text}
""",
            from_=TWILIO_NUMBER,
            to=number
        )

        print("📲 SMS Sent:", message.sid)

    except Exception as e:
        print("❌ SMS Error:", e)

# 📧 EMAIL ALERT (WITH AUDIO + LOCATION)
def send_email_alert(to_email, sos_id, user_name, message, location):

    try:
        EMAIL_ADDRESS = os.environ.get("EMAIL_ADDRESS")
        EMAIL_PASSWORD = os.environ.get("EMAIL_PASSWORD")

        msg = EmailMessage()
        msg["Subject"] = f"🚨 SOS ALERT - {user_name}"
        msg["From"] = EMAIL_ADDRESS
        msg["To"] = to_email

        msg.set_content(f"""
🚨 SOS ALERT

User: {user_name}
Message: {message}
SOS ID: {sos_id}

📍 Location:
{location}
""")

        # 🎧 Attach audio
        audio_path = os.path.join("backend", "uploads", "audio", f"{sos_id}.webm")

        if os.path.exists(audio_path):
            with open(audio_path, "rb") as f:
                msg.add_attachment(
                    f.read(),
                    maintype="audio",
                    subtype="webm",
                    filename=f"{sos_id}.webm"
                )

        with smtplib.SMTP_SSL("smtp.gmail.com", 465) as smtp:
            smtp.login(EMAIL_ADDRESS, EMAIL_PASSWORD)
            smtp.send_message(msg)

        print("📧 Email Sent")

    except Exception as e:
        print("❌ Email Error:", e)

# 🚨 CREATE SOS
@sos_bp.route("/api/sos", methods=["POST"])
def trigger_sos():
    try:
        data = request.get_json()

        user_name = data.get("user_name")
        message = data.get("message")
        location = data.get("location")
        latitude = data.get("latitude")       # ✅ Extract from frontend
        longitude = data.get("longitude")     # ✅ Extract from frontend
        trigger_mode = data.get("trigger_mode")
        conn = get_db_connection()
        cursor = conn.cursor(dictionary=True)

        cursor.execute(
            "SELECT contact_phone, email FROM users WHERE name=%s",
            (user_name,)
        )
        user = cursor.fetchone()

        if not user:
            return jsonify({"error": "User not found"}), 404

        sos_id = "SOS-" + str(uuid.uuid4())[:8]

        cursor.execute("""
            INSERT INTO sos_alerts 
            (sos_id, user_name, message, status, location, latitude, longitude, trigger_mode, severity, evidence_status, created_at)
            VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, NOW())
        """, (
                sos_id,
                user_name,
                message,
                "Triggered",
                location,       # from frontend
                latitude,       # from frontend
                longitude,      # from frontend
                trigger_mode,   # e.g., "double_equal"
                "High",           # severity (if any)
                None,           # evidence_status (default)
            ))
        conn.commit()

        # 🔥 TRIGGER ALERTS
        send_call_alert(user["contact_phone"])
        send_sms_alert(user["contact_phone"], user_name, location)

        cursor.close()
        conn.close()

        return jsonify({"sos_id": sos_id}), 201

    except Exception as e:
        print("❌ ERROR:", e)
        return jsonify({"error": str(e)}), 500

@sos_bp.route("/api/upload_audio", methods=["POST"])
def upload_audio():
    try:
        data = request.get_json()

        audio_data = data.get("audio")
        sos_id = data.get("sos_id")
        user_name = data.get("user_name")
        message = data.get("message")
        location = data.get("location", "Location not available")

        # 🔥 Decode audio
        audio_base64 = audio_data.split(",")[1]
        audio_bytes = base64.b64decode(audio_base64)

        folder = os.path.join("backend", "uploads", "audio")
        os.makedirs(folder, exist_ok=True)

        file_path = os.path.join(folder, f"{sos_id}.webm")

        with open(file_path, "wb") as f:
            f.write(audio_bytes)

        print("🎧 Audio Saved")

        # 🔥 DB CONNECTION (ONLY ONCE)
        conn = get_db_connection()
        cursor = conn.cursor(dictionary=True)

        # ✅ UPDATE AUDIO PATH
        cursor.execute("""
            UPDATE sos_alerts
            SET audio_file=%s
            WHERE sos_id=%s
        """, (file_path, sos_id))

        # ✅ GET USER EMAIL
        cursor.execute(
            "SELECT email FROM users WHERE name=%s",
            (user_name,)
        )
        user = cursor.fetchone()

        conn.commit()

        # ✅ SEND EMAIL
        if user:
            send_email_alert(
                user["email"],
                sos_id,
                user_name,
                message,
                location
            )

        # 🔒 CLOSE CONNECTION (ONLY ONCE)
        cursor.close()
        conn.close()

        return jsonify({"message": "Audio uploaded & email sent"})

    except Exception as e:
        print("❌ AUDIO ERROR:", e)
        return jsonify({"error": str(e)}), 500
