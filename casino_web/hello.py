from flask import Flask, render_template, redirect, url_for, session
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
    first_number = random.randint(1, 9)
    second_number = random.randint(1, 9)
    third_number = random.randint(1, 9)
    def get_equal_numbers(numbers):
        return all(x == numbers[0] for x in numbers)
    return render_template("random_numbers.html", first_number=first_number, second_number=second_number, third_number=third_number)


if __name__ == "__main__":
    app.run(debug=True)
