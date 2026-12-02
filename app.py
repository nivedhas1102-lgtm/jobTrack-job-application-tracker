from flask import Flask, render_template, request, redirect, url_for, flash
import sqlite3
from pathlib import Path

app = Flask(__name__)
app.secret_key = "change-this-secret-key"
DB_PATH = Path(__file__).with_name("jobtrack.db")
STATUSES = ["Applied", "Interview", "Selected", "Rejected"]

def get_db():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    with get_db() as db:
        db.execute("""
            CREATE TABLE IF NOT EXISTS applications (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                company TEXT NOT NULL,
                role TEXT NOT NULL,
                applied_date TEXT NOT NULL,
                status TEXT NOT NULL DEFAULT 'Applied',
                notes TEXT DEFAULT ''
            )
        """)

@app.route("/")
def index():
    with get_db() as db:
        jobs = db.execute("SELECT * FROM applications ORDER BY applied_date DESC, id DESC").fetchall()
        counts = {status: db.execute(
            "SELECT COUNT(*) FROM applications WHERE status = ?", (status,)
        ).fetchone()[0] for status in STATUSES}
    return render_template("index.html", jobs=jobs, counts=counts, statuses=STATUSES)

@app.route("/add", methods=["POST"])
def add_job():
    company = request.form.get("company", "").strip()
    role = request.form.get("role", "").strip()
    applied_date = request.form.get("applied_date", "").strip()
    status = request.form.get("status", "Applied")
    notes = request.form.get("notes", "").strip()

    if not company or not role or not applied_date:
        flash("Please fill in company, role, and applied date.", "error")
        return redirect(url_for("index"))
    if status not in STATUSES:
        status = "Applied"

    with get_db() as db:
        db.execute(
            "INSERT INTO applications (company, role, applied_date, status, notes) VALUES (?, ?, ?, ?, ?)",
            (company, role, applied_date, status, notes)
        )
    flash("Application added successfully.", "success")
    return redirect(url_for("index"))

@app.route("/update/<int:job_id>", methods=["POST"])
def update_job(job_id):
    status = request.form.get("status", "Applied")
    if status in STATUSES:
        with get_db() as db:
            db.execute("UPDATE applications SET status = ? WHERE id = ?", (status, job_id))
        flash("Application status updated.", "success")
    return redirect(url_for("index"))

@app.route("/delete/<int:job_id>", methods=["POST"])
def delete_job(job_id):
    with get_db() as db:
        db.execute("DELETE FROM applications WHERE id = ?", (job_id,))
    flash("Application deleted.", "success")
    return redirect(url_for("index"))

if __name__ == "__main__":
    init_db()
    app.run(debug=True)
