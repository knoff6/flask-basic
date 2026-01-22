from flask import Flask, request, redirect, session, url_for, render_template
import sqlite3

app = Flask(__name__)
app.secret_key = "secret"

def db():
    conn = sqlite3.connect("users.db")
    conn.execute("CREATE TABLE IF NOT EXISTS users (email TEXT PRIMARY KEY, password TEXT)")
    return conn

@app.route("/")
def home(): return redirect(url_for("login"))

@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        email, pw = request.form["email"], request.form["password"]
        try:
            db().execute("INSERT INTO users VALUES (?, ?)", (email, pw)).connection.commit()
            return redirect(url_for("login"))
        except: return "Email exists. <a href='/login'>Login</a>"
    return render_template("register.html")

@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        email, pw = request.form["email"], request.form["password"]
        user = db().execute("SELECT * FROM users WHERE email=? AND password=?", (email, pw)).fetchone()
        if user:
            session["user"] = email
            return redirect(url_for("dashboard"))
        return "Invalid credentials. <a href='/login'>Try again</a>"
    return render_template("login.html")

@app.route("/dashboard")
def dashboard():
    if "user" not in session: return redirect(url_for("login"))
    return render_template("dashboard.html", email=session["user"])

@app.route("/logout")
def logout():
    session.pop("user", None)
    return redirect(url_for("login"))

if __name__ == "__main__": app.run(debug=True)
