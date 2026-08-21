import mysql.connector

import os

def get_db_connection():
    connection = mysql.connector.connect(
        host=os.environ.get("DB_HOST", "localhost"),
        user=os.environ.get("DB_USER"),
        password=os.environ.get("DB_PASSWORD"),
        database=os.environ.get("DB_NAME", "shaktivox_db")
    )
    return connection
# test connection
if __name__ == "__main__":
    try:
        conn = get_db_connection()
        if conn.is_connected():
            print("✅ MySQL connected successfully!")
            conn.close()
    except Exception as e:
        print("❌ Error:", e)