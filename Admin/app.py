import json
from flask import Flask, render_template, request, redirect, url_for, session
import secrets

app = Flask(__name__)
app.secret_key = secrets.token_hex(16)

# Chargement des utilisateurs
with open("Admin/users.json", "r") as f:
    users = json.load(f)

@app.route("/")
def home():
    return render_template("login.html")

@app.route("/login", methods=["POST"])
def login():
    username = request.form["username"]
    password = request.form["password"]
    if username in users and users[username] == password:
        session["user"] = username
        return redirect(url_for("assistant"))
    else:
        return "Échec de connexion. Vérifiez vos identifiants."

@app.route("/assistant")
def assistant():
    if "user" in session:
        return render_template("assistant.html", username=session["user"])
    return redirect(url_for("home"))

@app.route("/register", methods=["GET", "POST"])
def register():
    global users
    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]

        if username in users:
            return "Nom d'utilisateur déjà pris, choisissez-en un autre."

        # Ajouter le nouvel utilisateur au dictionnaire
        users[username] = password

        # Enregistrer dans le fichier JSON
        with open("Admin/users.json", "w") as f:
            json.dump(users, f, indent=4)

        return redirect(url_for("home"))
    return render_template("register.html")

if __name__ == "__main__":
    app.run(port=5000, debug=True)
