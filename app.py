import os
import pickle
import sqlite3
from functools import wraps
from pathlib import Path

from flask import (
    Flask,
    flash,
    redirect,
    render_template,
    request,
    session,
    url_for,
)
from werkzeug.security import check_password_hash, generate_password_hash


BASE_DIR = Path(__file__).resolve().parent
MODEL_PATH = BASE_DIR / "spam_model.pkl"
DATABASE_PATH = BASE_DIR / "database.db"

if not MODEL_PATH.exists():
    raise FileNotFoundError(
        f"Trained model not found at {MODEL_PATH}. Run 'python train_model.py' first."
    )

with MODEL_PATH.open("rb") as file:
    model = pickle.load(file)

app = Flask(__name__)
app.config["MAX_CONTENT_LENGTH"] = 64 * 1024
app.config["DATABASE_PATH"] = DATABASE_PATH
app.secret_key = os.environ.get(
    "SECRET_KEY",
    "change-this-development-key",
)


def get_db() -> sqlite3.Connection:
    conn = sqlite3.connect(app.config["DATABASE_PATH"])
    conn.row_factory = sqlite3.Row
    return conn


def init_db() -> None:
    conn = get_db()
    conn.execute(
        """
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT UNIQUE NOT NULL,
            password TEXT NOT NULL
        )
        """
    )
    conn.execute(
        """
        CREATE TABLE IF NOT EXISTS history (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            email_text TEXT NOT NULL,
            result TEXT NOT NULL,
            date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY(user_id) REFERENCES users(id)
        )
        """
    )
    conn.commit()
    conn.close()


def login_required(function):
    @wraps(function)
    def wrapper(*args, **kwargs):
        if "user_id" not in session:
            return redirect(url_for("login"))
        return function(*args, **kwargs)

    return wrapper


@app.route("/")
def home():
    if "user_id" in session:
        return redirect(url_for("dashboard"))
    return redirect(url_for("login"))


@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        name = request.form.get("name", "").strip()
        email = request.form.get("email", "").strip().lower()
        password = request.form.get("password", "")

        if not name or not email or len(password) < 8:
            flash("Enter valid details. Password must be 8 characters.")
            return redirect(url_for("register"))

        conn = get_db()
        try:
            conn.execute(
                """
                INSERT INTO users (name, email, password)
                VALUES (?, ?, ?)
                """,
                (name, email, generate_password_hash(password)),
            )
            conn.commit()
        except sqlite3.IntegrityError:
            flash("Email already registered.")
            return redirect(url_for("register"))
        finally:
            conn.close()

        flash("Registration successful! Please login.")
        return redirect(url_for("login"))

    return render_template("register.html")


@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        email = request.form.get("email", "").strip().lower()
        password = request.form.get("password", "")

        conn = get_db()
        user = conn.execute(
            "SELECT * FROM users WHERE email = ?",
            (email,),
        ).fetchone()
        conn.close()

        if user and check_password_hash(user["password"], password):
            session.clear()
            session["user_id"] = user["id"]
            session["user_name"] = user["name"]
            return redirect(url_for("dashboard"))

        flash("Invalid email or password.")

    return render_template("login.html")


@app.route("/dashboard")
@login_required
def dashboard():
    return render_template("dashboard.html", name=session["user_name"])


@app.route("/detect", methods=["GET", "POST"])
@login_required
def detect():
    if request.method == "POST":
        email_text = request.form.get("email", "").strip()

        if not email_text or len(email_text) > 10000:
            flash("Enter email text within 10000 characters.")
            return redirect(url_for("dashboard"))

        prediction = str(model.predict([email_text])[0]).lower()
        result = "Spam" if prediction == "spam" else "Not Spam"

        conn = get_db()
        conn.execute(
            """
            INSERT INTO history (user_id, email_text, result)
            VALUES (?, ?, ?)
            """,
            (session["user_id"], email_text, result),
        )
        conn.commit()
        conn.close()

        return render_template(
            "result.html",
            result=result,
            email=email_text,
        )

    return redirect(url_for("dashboard"))


@app.route("/history")
@login_required
def history():
    conn = get_db()
    records = conn.execute(
        """
        SELECT * FROM history
        WHERE user_id = ?
        ORDER BY date DESC
        """,
        (session["user_id"],),
    ).fetchall()
    conn.close()

    return render_template("history.html", records=records)


@app.route("/logout")
@login_required
def logout():
    session.clear()
    flash("You have logged out successfully.")
    return redirect(url_for("login"))


if __name__ == "__main__":
    init_db()
    app.run(debug=True)
