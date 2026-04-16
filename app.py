from flask import Flask, request, jsonify
import psycopg2
import os

app = Flask(__name__)

# Get database URL from Render
DATABASE_URL = os.getenv("DATABASE_URL")

def get_connection():
    return psycopg2.connect(DATABASE_URL)

@app.route("/")
def home():
    return "API is running"

@app.route("/submit_form", methods=["POST"])
def submit_form():
    data = request.json

    numberplate = data.get("numberplate")
    name = data.get("name")
    visit_from = data.get("visit_from")
    datetime_val = data.get("datetime")

    try:
        conn = get_connection()
        cur = conn.cursor()

        cur.execute("""
            INSERT INTO visitors (numberplate, name, visit_from, datetime)
            VALUES (%s, %s, %s, %s)
        """, (numberplate, name, visit_from, datetime_val))

        conn.commit()
        cur.close()
        conn.close()

        return jsonify({"message": "Data inserted"}), 200

    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == "__main__":
    app.run()