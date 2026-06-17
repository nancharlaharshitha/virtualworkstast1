from flask import Flask, render_template, request, jsonify
import sqlite3

app = Flask(__name__)

# Create database and table
def init_db():
    conn = sqlite3.connect("notes.db")
    cur = conn.cursor()

    cur.execute("""
        CREATE TABLE IF NOT EXISTS notes(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            note TEXT NOT NULL
        )
    """)

    conn.commit()
    conn.close()

init_db()

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/add_note', methods=['POST'])
def add_note():
    data = request.get_json()
    note = data['note']

    conn = sqlite3.connect("notes.db")
    cur = conn.cursor()

    cur.execute(
        "INSERT INTO notes(note) VALUES(?)",
        (note,)
    )

    conn.commit()
    conn.close()

    return jsonify({"message": "Note Added Successfully"})

@app.route('/notes')
def get_notes():

    conn = sqlite3.connect("notes.db")
    cur = conn.cursor()

    cur.execute("SELECT * FROM notes")
    notes = cur.fetchall()

    conn.close()

    return jsonify(notes)

if __name__ == '__main__':
    app.run(debug=True)