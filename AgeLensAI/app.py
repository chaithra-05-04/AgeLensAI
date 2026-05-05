from flask import Flask, render_template, request, redirect, session
import joblib
import sqlite3

app = Flask(__name__)
app.secret_key = "bioai"

model = joblib.load("model.pkl")

# Create DB
def init_db():
    conn = sqlite3.connect("users.db")
    c = conn.cursor()
    c.execute('''CREATE TABLE IF NOT EXISTS users
                 (username TEXT, password TEXT)''')
    conn.commit()
    conn.close()

init_db()

@app.route("/")
def home():
    return redirect("/login")


@app.route("/login", methods=["GET","POST"])
def login():
    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]

        conn = sqlite3.connect("users.db")
        c = conn.cursor()
        c.execute("SELECT * FROM users WHERE username=? AND password=?",(username,password))
        user = c.fetchone()
        conn.close()

        if user:
            session["user"] = username
            return redirect("/dashboard")

    return render_template("login.html")


@app.route("/register", methods=["GET","POST"])
def register():
    if request.method == "POST":

        username = request.form["username"]
        password = request.form["password"]

        conn = sqlite3.connect("users.db")
        c = conn.cursor()
        c.execute("INSERT INTO users VALUES (?,?)",(username,password))
        conn.commit()
        conn.close()

        return redirect("/login")

    return render_template("register.html")


@app.route("/dashboard", methods=["GET","POST"])
def dashboard():

    if "user" not in session:
        return redirect("/login")

    result = None

    if request.method == "POST":

        age = float(request.form["age"])
        height = float(request.form["height"])
        weight = float(request.form["weight"])
        sleep = float(request.form["sleep"])
        exercise = float(request.form["exercise"])
        smoking = int(request.form["smoking"])
        alcohol = int(request.form["alcohol"])
        stress = float(request.form["stress"])
        bp = float(request.form["bp"])

        data = [[age,height,weight,sleep,exercise,smoking,alcohol,stress,bp]]

        prediction = model.predict(data)[0]

        diff = prediction - age

        if diff < 0:
            risk = "Low"
        elif diff < 5:
            risk = "Medium"
        else:
            risk = "High"

        result = {
            "age":age,
            "bio":round(prediction,2),
            "diff":round(diff,2),
            "risk":risk
        }

    return render_template("dashboard.html",result=result,username=session["user"])


@app.route("/logout")
def logout():
    session.clear()
    return redirect("/login")


if __name__ == "__main__":
    app.run(debug=True)