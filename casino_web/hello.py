from flask import Flask, render_template, redirect, url_for, session, request
from dotenv import load_dotenv
from static.config import CONFIG, PROFIT_OUTPUT
import random
import os
import math
import sqlite3
import re

load_dotenv()

app = Flask(__name__)
SECRET_KEY = os.getenv("SECRET_KEY")
app.config["SECRET_KEY"] = SECRET_KEY


@app.route("/")
def hello_world():
    return render_template("main.html")


@app.route("/game", methods=["POST", "GET"])
def game():
    return render_template(
        "game.html", credit_safe=session["credit_safe"], game_mode=session["game_mode"]
    )


@app.route("/increase")
def increase_credits():
    session["credit_safe"] += 100
    return render_template("game.html", credit_safe=session["credit_safe"])


@app.route("/decrease")
def decrease_credits():
    session["credit_safe"] -= 100
    return render_template("game.html", credit_safe=session["credit_safe"])


@app.route("/big_increase")
def big_increase_credits():
    session["credit_safe"] += 10000000000000000000000000000000000
    return render_template("/game.html", credit_safe=session["credit_safe"])


@app.route("/reset")
def reset_credits():
    session["credit_safe"] = 0
    return render_template("game.html", credit_safe=session["credit_safe"])


@app.route("/random_numbers")
def random_numbers():
    return render_template(
        "random_numbers.html",
        first_number=session["first_number"],
        second_number=session["second_number"],
        third_number=session["third_number"],
        credit_safe=session["credit_safe"],
        balance=session["balance"],
        effectiv_profit=session["effectiv_profit"],
        balance_expression=session["balance_expression"],
        balance_amount=session["balance_amount"],
        expression=session["expression"],
        balance_expression_2=session["balance_expression_2"],
    )


@app.route("/place_bet")
def place_bet():
    return render_template("place_bet.html", credit_safe=session["credit_safe"])


@app.route("/validate_bet", methods=["POST"])
def validate_bet():
    try:
        session["money_bet"] = int(request.form["money_bet"])
        if session["money_bet"] <= 0 or session["money_bet"] > session["credit_safe"]:
            return render_template(
                "non_valid_bet.html", credit_safe=session["credit_safe"]
            )
        else:
            return redirect(url_for("calculate_profit"))
    except ValueError:
        return render_template("non_valid_bet.html", credit_safe=session["credit_safe"])


@app.route("/non_valid_bet", methods=["POST"])
def non_valid_bet():
    try:
        session["money_bet"] = int(request.form["money_bet"])
        if session["money_bet"] <= 0 or session["money_bet"] > session["credit_safe"]:
            return render_template(
                "non_valid_bet.html", credit_safe=session["credit_safe"]
            )
        else:
            session["credit_safe"] -= session["money_bet"]
            return render_template(
                "random_numbers.html",
                credit_safe=session["credit_safe"],
                money_bet=session["money_bet"],
            )
    except ValueError:
        return render_template("non_valid_bet.html", credit_safe=session["credit_safe"])


@app.route("/credits")
def credits():
    return render_template("credits.html")


@app.route("/options")
def options():
    return render_template("options.html")


@app.route("/bet_all_in")
def all_in():
    credit_safe = session["credit_safe"]
    all_in_bet = math.floor(credit_safe)
    return render_template(
        "bet_all_in.html",
        credit_safe_bet=all_in_bet,
        credit_safe=session["credit_safe"],
    )


@app.route("/bet_half_in")
def half_in():
    session["half_credit_safe"] = session["credit_safe"] / 2
    half_credit_safe = session["half_credit_safe"]
    half_credit_safe = f"{half_credit_safe:.0f}"
    return render_template(
        "bet_half_in.html",
        credit_safe=session["credit_safe"],
        half_credit_safe=half_credit_safe,
    )


@app.route("/game_mode")
def choose_game_mode():
    return render_template("game_mode.html")


@app.route("/calculate_profit")
def calculate_profit():
    session["credit_safe"] -= session["money_bet"]
    first_number = session["first_number"] = random.randint(1, 9)
    second_number = session["second_number"] = random.randint(1, 9)
    third_number = session["third_number"] = random.randint(1, 9)
    numbers = [first_number, second_number, third_number]
    if all(x == numbers[0] for x in numbers):
        profit_mode = "triple"
    elif (
        first_number == second_number
        or first_number == third_number
        or second_number == third_number
    ):
        profit_mode = "double"
    else:
        profit_mode = "single"
    game_mode = session["game_mode"]
    for confs in CONFIG[game_mode][profit_mode]:
        if session["money_bet"] >= confs["threshold"]:
            session["profit_calculated"] = session["money_bet"] * confs["profit"]
            session["profit_calculated"] = round(session["profit_calculated"], 2)
            session["career_profit"] += session["profit_calculated"]
            session["career_spins"] += 1
            session["credit_safe"] += session["profit_calculated"]
            session["effectiv_profit"] = (
                session["profit_calculated"] - session["money_bet"]
            )
            if session["effectiv_profit"] >= 0:
                session["balance"] = "profit"
                session["balance_expression"] = "Win"
                session["balance_expression_2"] = "Won"
                session["balance_amount"] = session["effectiv_profit"]
            else:
                session["balance"] = "loss"
                session["balance_expression"] = "Loss"
                session["balance_expression_2"] = "Lost"
                session["balance_amount"] = session["effectiv_profit"] * -1

            balance_amount = session["balance_amount"]
            balance_amount = round(balance_amount, 2)
            balance = session["balance"]
            for confs in PROFIT_OUTPUT[balance]:
                if session["effectiv_profit"] >= confs["threshold"]:
                    session["expression"] = confs["expression"]
                    break
            return redirect(url_for("random_numbers"))


@app.route("/career_stats")
def career_stats():
    return render_template(
        "career_stats.html",
        career_spins=session["career_spins"],
        career_profit=session["career_profit"],
    )


@app.route("/load_score", methods=["POST"])
def load_score():
    if request.method == "POST":
        if "continue-button" in request.form:
            return redirect(url_for("game"))

        if "normal-button" in request.form:
            session["game_mode"] = "normal"

        elif "hardcore-button" in request.form:
            session["game_mode"] = "hardcore"

        elif "troll-button" in request.form:
            session["game_mode"] = "troll"
    db_path = os.path.join(os.path.dirname(__file__), "databases/user_info.db")
    with sqlite3.connect(db_path) as connection:
        cur = connection.cursor()
        cur.execute(
            "SELECT savestate.id, savestate.balance FROM users JOIN savestate ON users.user_ID = savestate.user_ID WHERE users.username = ? AND savestate.mode = ? ",
            (session["username"], session["game_mode"]),
        )
        savestates = cur.fetchall()

    if savestates:
        return render_template("show_savestate.html", savestates=savestates)
    return render_template("no_savestate.html")


@app.route("/save_score")
def save_score():
    db_path = os.path.join(os.path.dirname(__file__), "databases/user_info.db")
    with sqlite3.connect(db_path) as connection:
        cur = connection.cursor()
        cur.execute(
            "UPDATE savestate SET balance = ?, career_profit = ?, career_spins = ? WHERE id = ?",
            (
                session["credit_safe"],
                session["career_profit"],
                session["career_spins"],
                session["savestate_id"],
            ),
        )
    return redirect("/game")


@app.route("/get_username", methods=["POST", "GET"])
def get_username():
    return render_template("get_username.html")


@app.route("/validate_username", methods=["POST"])
def validate_username():
    if request.method == "POST":
        pattern = r"^[A-Za-z0-9_]+$"
        session["username"] = request.form["username"]
        if re.match(pattern, session["username"]) and session["username"] is not None:
            return redirect(url_for("load_user"))
        else:
            return redirect(url_for("non_valid_username"))


@app.route("/non_valid_username", methods=["POST", "GET"])
def non_valid_username():
    return render_template("non_valid_username.html")


@app.route("/load_user")
def load_user():
    db_path = os.path.join(os.path.dirname(__file__), "databases/user_info.db")
    with sqlite3.connect(db_path) as connection:
        cur = connection.cursor()
        cur.execute(
            "SELECT username FROM users WHERE username = ?", (session["username"],)
        )
        user_data = cur.fetchone()
        if not user_data:
            cur.execute(
                "INSERT INTO users (username) VALUES (?)", (session["username"],)
            )
        return redirect(url_for("choose_game_mode"))


@app.route("/no_savestate")
def no_savestate():
    return render_template("no_savestate.html")


@app.route("/show_savestate")
def show_savestate():
    return render_template("show_savestate.html")


@app.route("/load_delete_savestate", methods=["POST"])
def load_delete_savestate():
    if request.method == "POST":
        if "delete-button" in request.form:
            session["savestate_id"] = request.form["savestate"]
            db_path = os.path.join(os.path.dirname(__file__), "databases/user_info.db")
            with sqlite3.connect(db_path) as connection:
                cur = connection.cursor()
                cur.execute(
                    "SELECT savestate.id, savestate.balance FROM users JOIN savestate ON users.user_ID = savestate.user_ID WHERE users.username = ? AND savestate.mode = ? ",
                    (session["username"], session["game_mode"]),
                )
                savestates = cur.fetchall()
                return render_template(
                    "delete_savestate_sure.html",
                    savestates=savestates,
                    savestate_id=session["savestate_id"],
                )
        if "load-button" in request.form:
            db_path = os.path.join(os.path.dirname(__file__), "databases/user_info.db")
            with sqlite3.connect(db_path) as connection:
                cur = connection.cursor()
                cur.execute(
                    "SELECT * FROM savestate WHERE id = ?", (request.form["savestate"],)
                )
                data = cur.fetchone()
                session["savestate_id"] = data[0]
                session["credit_safe"] = data[3]
                session["career_profit"] = data[4]
                session["career_spins"] = data[5]
            return redirect(url_for("game"))
        if "final-delete" in request.form:
            db_path = os.path.join(os.path.dirname(__file__), "databases/user_info.db")
            with sqlite3.connect(db_path) as connection:
                cur = connection.cursor()
                cur.execute(
                    "DELETE FROM savestate WHERE id = ?", (session["savestate_id"],)
                )
                cur.execute(
                    "SELECT savestate.id, savestate.balance FROM users JOIN savestate ON users.user_ID = savestate.user_ID WHERE users.username = ? AND savestate.mode = ? ",
                    (session["username"], session["game_mode"]),
                )
                savestates = cur.fetchall()
                return render_template("show_savestate.html", savestates=savestates)
        if "keep-button" in request.form:
            db_path = os.path.join(os.path.dirname(__file__), "databases/user_info.db")
            with sqlite3.connect(db_path) as connection:
                cur = connection.cursor()
                cur.execute(
                    "SELECT savestate.id, savestate.balance FROM users JOIN savestate ON users.user_ID = savestate.user_ID WHERE users.username = ? AND savestate.mode = ? ",
                    (session["username"], session["game_mode"]),
                )
                savestates = cur.fetchall()
                return render_template("show_savestate.html", savestates=savestates)


@app.route("/test")
def test():
    return render_template("test.html")


@app.route("/create_savestate", methods=["POST"])
def create_savestate():
    if request.method == "POST":
        db_path = os.path.join(os.path.dirname(__file__), "databases/user_info.db")
        with sqlite3.connect(db_path) as connection:
            cur = connection.cursor()
            cur.execute(
                "SELECT user_ID FROM users WHERE username = ?", (session["username"],)
            )
            data = cur.fetchone()
            user_ID = data[0]
            cur.execute(
                "INSERT INTO savestate (user_ID, mode) VALUES (?,?)",
                (user_ID, session["game_mode"]),
            )
            connection.commit()

            cur.execute(
                "SELECT savestate.id, savestate.balance FROM users JOIN savestate ON users.user_ID = savestate.user_ID WHERE users.username = ? AND savestate.mode = ? ",
                (session["username"], session["game_mode"]),
            )
            savestates = cur.fetchall()
            return render_template("show_savestate.html", savestates=savestates)


if __name__ == "__main__":
    app.run(debug=True, port=8080)
