import os
import sqlite3
from flask import Flask, render_template, jsonify, request

app = Flask(__name__)

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATABASE = os.path.join(BASE_DIR, "instance", "team.db")


def get_connection():
    connection = sqlite3.connect(DATABASE)
    connection.row_factory = sqlite3.Row
    return connection


def initialize_database():
    os.makedirs(os.path.dirname(DATABASE), exist_ok=True)

    with get_connection() as connection:
        connection.execute("""
            CREATE TABLE IF NOT EXISTS team_members (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                role TEXT NOT NULL,
                department TEXT NOT NULL,
                available INTEGER NOT NULL DEFAULT 1
            )
        """)

        count = connection.execute(
            "SELECT COUNT(*) FROM team_members"
        ).fetchone()[0]

        if count == 0:
            members = [
                ("Alex Johnson", "Senior Developer", "Engineering", 1),
                ("Sarah Chen", "UX Designer", "Design", 0),
                ("Michael Taylor", "Project Manager", "Management", 1),
                ("Emily Davis", "Marketing Lead", "Marketing", 1),
                ("Daniel Wilson", "Backend Developer", "Engineering", 0),
                ("Sophia Brown", "Frontend Developer", "Engineering", 1),
                ("James Miller", "QA Engineer", "Testing", 1),
                ("Olivia Garcia", "Product Designer", "Design", 0)
            ]

            connection.executemany("""
                INSERT INTO team_members
                (name, role, department, available)
                VALUES (?, ?, ?, ?)
            """, members)


def get_members():
    with get_connection() as connection:
        rows = connection.execute("""
            SELECT * FROM team_members ORDER BY id
        """).fetchall()

    return [dict(row) for row in rows]


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/api/members", methods=["GET"])
def members():
    data = get_members()

    available = sum(member["available"] for member in data)
    busy = len(data) - available

    return jsonify({
        "success": True,
        "members": data,
        "total": len(data),
        "available": available,
        "busy": busy
    })


@app.route("/api/members/<int:member_id>", methods=["PATCH"])
def update_availability(member_id):
    data = request.get_json(silent=True) or {}

    status = data.get("available")

    if not isinstance(status, bool):
        return jsonify({
            "success": False,
            "message": "Availability must be true or false."
        }), 400

    with get_connection() as connection:
        result = connection.execute("""
            UPDATE team_members
            SET available = ?
            WHERE id = ?
        """, (int(status), member_id))

        if result.rowcount == 0:
            return jsonify({
                "success": False,
                "message": "Team member not found."
            }), 404

    return jsonify({
        "success": True,
        "id": member_id,
        "available": status,
        "message": "Availability updated successfully."
    })


if __name__ == "__main__":
    initialize_database()
    print("Team Availability Tracker is ready!")
    app.run(debug=True)
