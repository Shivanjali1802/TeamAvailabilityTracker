from flask import Flask, render_template, jsonify
import sqlite3

app = Flask(__name__)

DATABASE = "team.db"


# -----------------------
# Database Connection
# -----------------------

def get_db():
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    return conn


# -----------------------
# Create Database
# -----------------------

def init_db():

    conn = get_db()

    conn.execute("""
    CREATE TABLE IF NOT EXISTS team(

        id INTEGER PRIMARY KEY AUTOINCREMENT,

        name TEXT,

        role TEXT,

        available INTEGER

    )
    """)

    count = conn.execute("SELECT COUNT(*) FROM team").fetchone()[0]

    if count == 0:

        members = [

            ("Alex Rivers","Senior Developer",1),

            ("Samantha Chen","UX Designer",0),

            ("Jordan Taylor","Project Manager",1),

            ("Maria Garcia","Marketing Lead",0),

            ("David Wilson","Backend Engineer",1),

            ("Emma Brown","QA Engineer",0)

        ]

        conn.executemany(

            "INSERT INTO team(name,role,available) VALUES(?,?,?)",

            members

        )

    conn.commit()

    conn.close()


# -----------------------
# Home
# -----------------------

@app.route("/")
def home():

    return render_template("index.html")


# -----------------------
# Get Team
# -----------------------

@app.route("/team")
def get_team():

    conn = get_db()

    members = conn.execute(

        "SELECT * FROM team ORDER BY id"

    ).fetchall()

    conn.close()

    result = []

    for member in members:

        result.append({

            "id": member["id"],

            "name": member["name"],

            "role": member["role"],

            "available": bool(member["available"])

        })

    return jsonify(result)


# -----------------------
# Toggle Availability
# -----------------------

@app.route("/toggle/<int:id>", methods=["POST"])
def toggle(id):

    conn = get_db()

    current = conn.execute(

        "SELECT available FROM team WHERE id=?",

        (id,)

    ).fetchone()

    new_status = 0 if current["available"] else 1

    conn.execute(

        "UPDATE team SET available=? WHERE id=?",

        (new_status, id)

    )

    conn.commit()

    conn.close()

    return jsonify({

        "success": True,

        "available": bool(new_status)

    })


# -----------------------
# Run App
# -----------------------

if __name__ == "__main__":

    init_db()

    app.run(debug=True)