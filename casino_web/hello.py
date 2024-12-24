from flask import Flask, render_template, redirect, url_for, session, request
import random

app = Flask(__name__)
app.secret_key = '9)y@+3Yc^[qc&qR'

@app.route("/")
def hello_world():
    return render_template("main.html")

@app.route("/game")
def game_screen():
    if "credit_safe" not in session:
        session["credit_safe"] = 1000
    return render_template("game.html", credit_safe=session["credit_safe"])

@app.route("/increase")
def increase_credits():
    session["credit_safe"] += 100
    return redirect(url_for("game_screen"))

@app.route("/decrease")
def decrease_credits():
    session["credit_safe"] -= 100
    return redirect(url_for("game_screen"))

@app.route("/big_increase")
def big_increase_credits():
    session["credit_safe"] += 10000000000000000000000000000000000
    return redirect(url_for("game_screen"))

@app.route("/reset")
def reset_credits():
    session["credit_safe"] = 0
    return redirect(url_for("game_screen"))

@app.route("/random_numbers")
def random_numbers():
    return render_template("random_numbers.html", first_number=session["first_number"], second_number=session["second_number"], third_number=session["third_number"], credit_safe=session["credit_safe"])

@app.route("/place_bet")
def place_bet():
    return render_template("place_bet.html", credit_safe=session["credit_safe"])

@app.route("/validate_bet", methods=["POST"])
def validate_bet():
    try:
        session["money_bet"] = int(request.form["money_bet"])
        if session["money_bet"] <= 0 or session["money_bet"] > session["credit_safe"]:
            return render_template("non_valid_bet.html", credit_safe=session["credit_safe"])
        else:
            session["credit_safe"] -= session["money_bet"]
            session["first_number"] = random.randint(1, 9)
            session["second_number"] = random.randint(1, 9)
            session["third_number"] = random.randint(1, 9)
            return redirect(url_for("random_numbers"))
    except ValueError:
        return render_template("non_valid_bet.html", credit_safe=session["credit_safe"])

@app.route("/non_valid_bet", methods=["POST"])
def non_valid_bet():
    try:
        session["money_bet"] = int(request.form["money_bet"])
        if session["money_bet"] <= 0 or session["money_bet"] > session["credit_safe"]:
            return render_template("non_valid_bet.html", credit_safe=session["credit_safe"])
        else:
            session["credit_safe"] -= session["money_bet"]
            return render_template("random_numbers.html", credit_safe=session["credit_safe"], money_bet=session["money_bet"])
    except ValueError:
        return render_template("non_valid_bet.html", credit_safe=session["credit_safe"])

@app.route("/credits")
def credits():
    return render_template("credits.html")

@app.route("/options")
def options():
    return render_template("options.html")

if __name__ == "__main__":
    app.run(debug=True, port=8080)
