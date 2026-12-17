import os
from flask import Flask, jsonify
import psycopg2

app = Flask(__name__)

def get_db_connection():
    return psycopg2.connect(
        host=os.getenv("DB_HOST", "db"),
        port=os.getenv("DB_PORT", "5432"),
        database=os.getenv("DB_NAME"),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD")
    )

@app.route("/health")
def health():
    return jsonify({"status": "healthy"}), 200

@app.route("/")
def home():
    try:
        conn = get_db_connection()
        cur = conn.cursor()

        cur.execute("SELECT COUNT(*) FROM siswa_pkl")
        jumlah = cur.fetchone()[0]

        cur.close()
        conn.close()

        return f"""
        <h1>Aplikasi Docker Berhasil!</h1>
        <p>Jumlah data siswa_pkl: {jumlah}</p>
        """
    except Exception as e:
        return f"Database error: {e}", 500

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
