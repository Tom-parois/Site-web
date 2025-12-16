from flask import Flask, render_template, redirect, url_for, request

app = Flask(__name__)

VALID_USERNAME = "tom_parois"
VALID_PASSWORD = "2008"

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/login", methods=["GET","POST"])
def login():
    if request.method == "POST" :
        username = request.form.get("username") #récupère le nom d'utilisateur
        password = request.form.get("password") #récupère le mot de passe 

        
        if username == VALID_USERNAME and password == VALID_PASSWORD:
            return redirect(url_for('home'))
        else:
            return redirect(url_for('login'))
    return render_template('login.html')

@app.route("/inscription")
def inscription():
    return render_template("inscription.html")


@app.route("/home")
def home():
    return render_template("home.html")

if __name__ == "__main__":
    app.run(debug=True)





