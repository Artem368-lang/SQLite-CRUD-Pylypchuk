print("Starting app.py")

from flask import Flask, render_template, request, redirect
import database_connector as db

app = Flask(__name__)

# Виклик створення таблиці перед запуском сервера
db.create_table()

@app.route("/")
def index():
    users = db.get_all_users()
    return render_template("index.html", users=users)

@app.route("/add", methods=["GET", "POST"])
def add():
    if request.method == "POST":
        name = request.form["name"]
        age = request.form["age"]
        db.add_user(name, age)
        return redirect("/")
    return render_template("add.html")

if __name__ == "__main__":
    print("Starting Flask server...")
    app.run(debug=True)
