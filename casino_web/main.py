from flask import Flask, render_template, redirect, url_for, session, request, jsonify  # type: ignore
from dotenv import load_dotenv  # type: ignore
from static.config import (
    CONFIG,
    PROFIT_OUTPUT,
    SAVESTATE_NAME_MAX_LENGTH,
    USERNAME_MAX_LENGTH,
)
from abc import ABC, abstractmethod
from functools import wraps
import json
import random
import os
import math
import mariadb  # type: ignore
import re

load_dotenv()

app = Flask(__name__)
SECRET_KEY = os.getenv("SECRET_KEY")
app.config["SECRET_KEY"] = SECRET_KEY

mariadb_password = os.getenv("MARIADB_USER_PASSWORD")


# decorators
def open_db_connection():
    try:
        connection = mariadb.connect(
            user="Casino",
            password=mariadb_password,
            host="mariadb",
            port=3306,
            database="Casino",
            autocommit=True,
        )
    except mariadb.Error as error:
        print(f"Error connecting to MariaDB Platform: {error}")
        raise error
    return connection.cursor()


def db_decorator(func):
    @wraps(func)
    def wrapper_func(*args, **kwargs):
        cur = open_db_connection()
        result = func(cur, *args, **kwargs)
        return result

    return wrapper_func


def db_decorator_class(func):
    @wraps(func)
    def wrapper_func(self, *args, **kwargs):
        cur = open_db_connection()
        result = func(self, cur, *args, **kwargs)
        return result

    return wrapper_func


# classes
class Item(ABC):
    def __init__(self, id=None):
        self.id = id
        if id is None:
            self.save_to_db()
        if id is not None:
            self.load_from_db()

    def as_dict(self):
        return {"slug": self.slug}

    @db_decorator_class
    def save_to_db(self, cur, id=None):
        json_st = json.dumps(self.as_dict())
        if self.id is None:
            cur.execute(
                "INSERT INTO items (savestate_id, item) VALUES (?, ?)",
                (session["savestate_id"], json_st),
            )
            self.id = cur.lastrowid
        else:
            cur.execute("UPDATE items SET item = ? WHERE id = ?", (json_st, self.id))

    @db_decorator_class
    def load_from_db(self, cur) -> dict:
        # TODO: Move to separate component/config/...
        cur.execute("SELECT item FROM items WHERE id = ?", (self.id,))
        json_str = cur.fetchone()
        item_dict = json.loads(json_str[0])
        self.slug = item_dict["slug"]
        return item_dict


class User:
    def __init__(self, username):
        self.name = username
        self.id = self.get_user_id()
        self.savestates = list(self.get_savestates())
        self.current_savestates = list(self.get_current_savestates())

    @staticmethod
    @db_decorator
    def get_or_create(cur, username):
        cur.execute("SELECT username, id FROM users WHERE username = ?", (username,))
        user_data = cur.fetchone()
        if not user_data:
            cur.execute("INSERT INTO users (username) VALUES (?)", (username,))
            session["user_id"] = cur.lastrowid
        else:
            session["user_id"] = user_data[1]

    @db_decorator_class
    def get_savestates(self, cur):
        cur.execute("SELECT id FROM savestate WHERE user_id = ?", (self.id,))
        savestate_ids = cur.fetchall()
        return [Savestate(row[0]) for row in savestate_ids]

    @db_decorator_class
    def get_user_id(self, cur):
        cur.execute("SELECT id FROM users WHERE username = ?", (self.name,))
        result = cur.fetchone()
        id = result[0]
        return id

    @db_decorator_class
    def get_current_savestates(self, cur):
        cur.execute(
            "SELECT id FROM savestate WHERE user_id = ? AND mode = ?",
            (self.id, session["game_mode"]),
        )
        results = cur.fetchall()
        return [Savestate(row[0]) for row in results]


class Savestate:
    @db_decorator_class
    def __init__(self, cur, id):
        self.id = id
        cur.execute(
            "SELECT name, balance, career_spins, career_profit, mode FROM savestate WHERE id = ?",
            (self.id,),
        )
        result = cur.fetchone()
        self.name = result[0]
        self.balance = int(result[1])
        self.career_spins = result[2]
        self.career_profit = result[3]
        self.items = list(self._load_items())
        self.game_mode = result[4]

    @classmethod
    @db_decorator
    def create(cur, user, name):
        cur.execute(
            "INSERT INTO savestate (user_id, name) VALUES (?, ?)", (user.id, name)
        )
        id = cur.lastrowid
        return Savestate(id)

    @db_decorator_class
    def _load_items(self, cur):
        cur.execute("SELECT id, item FROM items WHERE savestate_id = ?", (self.id,))
        results = cur.fetchall()
        for row in results:
            SavestateItem(row[0])
        for record in results:
            item_id = record[0]
            item_dict = json.loads(record[1])
            # {"slug": "GoldenTicket", "charge": 2}
            ItemClass = SLUG_CLASS_MAP.get(item_dict.pop("slug"), None)
            # ItemClass = GoldenTicket
            if ItemClass and ItemClass.slug != "VIPMembership":
                item = ItemClass(item_id)
                item.savestate = self
                # item = GoldenTicket(item_id, **item_dict)
                yield item

    def get_item_by_slug(self, slug):
        return next((item for item in self.items if item.slug == slug), None)


class SavestateItem:
    def __init__(self, id):
        self.id = id
        self.name = self.get_item_name()

    @db_decorator_class
    def get_item_name(self, cur):
        cur.execute("SELECT item FROM items WHERE id = ?", (self.id,))
        result = cur.fetchone()
        return result


class LuckModifier(Item):
    @abstractmethod
    def modify_luck(self, original: float) -> float: ...


class LuckMultiplier(LuckModifier):
    luck_factor = 1

    def modify_luck(self, original: int) -> int:
        return original * self.luck_factor


class JackpotModifier(Item):
    @abstractmethod
    def modify_jackpot(self, original: float) -> float: ...


class JackpotMultiplier(JackpotModifier):
    multiplier = 1

    @db_decorator
    def modify_jackpot(cur, self, jackpot: float) -> float:
        if hasattr(self, "charges"):
            if self.charges > 0 and self.active:
                self.charges -= 1
                jackpot *= self.multiplier
                self.save_to_db()
        else:
            jackpot *= self.multiplier
        return jackpot


@db_decorator
def remove_items(cur):
    mysavestate = Savestate(session["savestate_id"])
    # delete items with charges where charges == 0 from db
    for item in mysavestate.items:
        if hasattr(item, "charges") and item.charges == 0:
            cur.execute("DELETE FROM items WHERE id = ?", (item.id,))
    # make new list with all the items that don't have charges or where charges > 0
    mysavestate.items = [
        item
        for item in mysavestate.items
        if not hasattr(item, "charges") or item.charges > 0
    ]


class GoldenStatue(JackpotMultiplier):
    multiplier = 2.5
    price = 1000000
    img_file = "golden_statue.png"
    name = "Golden Statue"
    description = "+150% Money Multiplier"
    slug = "GoldenStatue"


class GoldenCoin(JackpotMultiplier):
    multiplier = 1.45
    price = 50000
    img_file = "golden_coin.png"
    name = "Golden Coin"
    description = "+45% Money Multiplier"
    slug = "GoldenCoin"


class GoldenTicket(JackpotMultiplier):
    multiplier = 3
    price = 150000
    img_file = "three_times_multiplier_ticket.png"
    name = "3x Profit Multiplier"
    description = "+200% Money Multiplier with 3 charges "
    slug = "GoldenTicket"
    active = True

    def __init__(self, id=None):
        self.charges = 3
        super().__init__(id)

    def as_dict(self):
        item_dict = super().as_dict()
        item_dict["charges"] = self.charges
        item_dict["active"] = self.active
        return item_dict

    def load_from_db(self) -> dict:
        properties = super().load_from_db()
        self.charges = properties["charges"]
        self.active = properties["active"]
        return properties


class Clover(LuckMultiplier):
    luck_factor = 4
    price = 1500000
    img_file = "clover.png"
    name = "Clover"
    description = "+300% Luck"
    slug = "Clover"


class VIPMembership:
    vip_game_access = True
    price = 200000
    img_file = "vip-membership.png"
    name = "VIP-Membership"
    description = "Grants you access to exclusive Games."
    slug = "VIPMembership"


class WeakLuckCharm(LuckMultiplier):
    luck_factor = 2
    price = 100000
    img_file = "weak_luck_amulet.png"
    name = "Weak Luck Amulet"
    description = "+100% Luck"
    slug = "WeakLuckCharm"


class StrongLuckCharm(LuckMultiplier):
    luck_factor = 3
    price = 350000
    img_file = "strong_luck_amulet.png"
    name = "Strong Luck Amulet"
    description = "+200% Luck"
    slug = "StrongLuckCharm"


class GoldenToilet(JackpotMultiplier, LuckMultiplier):
    multiplier = 4
    luck_factor = 3
    price = 5000000
    img_file = "golden_toilet.png"
    name = "Golden Toilet"
    description = "+300% Money Multiplier, 200% Luck"
    slug = "GoldenToilet"


SLUG_CLASS_MAP = {
    "GoldenStatue": GoldenStatue,
    "GoldenTicket": GoldenTicket,
    "Clover": Clover,
    "VIPMembership": VIPMembership,
    "WeakLuckCharm": WeakLuckCharm,
    "StrongLuckCharm": StrongLuckCharm,
    "GoldenToilet": GoldenToilet,
    "GoldenCoin": GoldenCoin,
}


class Shop:
    store = [
        GoldenTicket,
        GoldenStatue,
        Clover,
        WeakLuckCharm,
        StrongLuckCharm,
        GoldenToilet,
        GoldenCoin,
    ]


# flask routes
@app.route("/")
def main():
    return render_template("main.html")


@app.route("/game", methods=["POST", "GET"])
def game():
    mysavestate = Savestate(session["savestate_id"])
    return render_template(
        "game.html", credit_safe=session["credit_safe"], mysavestate=mysavestate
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
            return redirect(url_for("get_profit"))
    except ValueError:
        return render_template("non_valid_bet.html", credit_safe=session["credit_safe"])


@app.route("/credits")
def credits():
    return render_template("credits.html")


@app.route("/options_game")
def options_game():
    myuser = User(session["username"])
    mysavestate = Savestate(session["savestate_id"])
    return render_template("options_game.html", myuser=myuser, mysavestate=mysavestate)


@app.route("/options_main")
def options_main():
    return render_template("options_main.html")


@app.route("/bet_all_in")
def all_in():
    credit_safe = session["credit_safe"]
    all_in_bet = math.floor(credit_safe)
    return render_template(
        "place_bet.html",
        bet=all_in_bet,
        credit_safe=session["credit_safe"],
    )


@app.route("/bet_half_in")
def half_in():
    half_credit_safe = halve_credit_safe()
    return render_template(
        "place_bet.html",
        credit_safe=session["credit_safe"],
        bet=half_credit_safe,
    )


@app.route("/game_mode")
def choose_game_mode():
    return render_template("game_mode.html")


@app.route("/calculate_profit")
def get_profit():
    get_calculated_profit()
    get_balance_expressions()
    save_game()
    return redirect(url_for("random_numbers"))


@app.route("/random_numbers")
def random_numbers():
    session["credit_safe"] = round(session["credit_safe"], 3)
    return render_template(
        "random_numbers.html",
        first_number=session["first_number"],
        second_number=session["second_number"],
        third_number=session["third_number"],
        credit_safe=session["credit_safe"],
        balance=session["balance"],
        expression=session["expression"],
        effectiv_profit=session["effectiv_profit"],
        balance_expression=session["balance_expression"],
        balance_amount=session["balance_amount"],
        balance_expression_2=session["balance_expression_2"],
    )


@app.route("/career_stats")
def career_stats():
    mysavestate = Savestate(session["savestate_id"])
    return render_template("career_stats.html", mysavestate=mysavestate)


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
    return redirect(url_for("show_savestate"))


@db_decorator
def save_game(cur):
    credit_safe = str(int(session["credit_safe"]))
    cur.execute(
        "UPDATE savestate SET balance = ?, career_profit = ?, career_spins = ? WHERE id = ?",
        (
            credit_safe,
            session["career_profit"],
            session["career_spins"],
            session["savestate_id"],
        ),
    )
    return redirect("/game")


@app.route("/get_username", methods=["POST", "GET"])
def get_username():
    return render_template("get_username.html", USERNAME_MAX_LENGTH=USERNAME_MAX_LENGTH)


@app.route("/validate_username", methods=["POST"])
def validate_username():
    if request.method == "POST":
        pattern = r"^[A-Za-z0-9_]+$"
        session["username"] = request.form["username"]
        if (
            session["username"] is not None
            and len(session["username"]) <= USERNAME_MAX_LENGTH
            and re.match(pattern, session["username"])
        ):
            return redirect(url_for("load_user"))
        else:
            return redirect(url_for("non_valid_username"))


@app.route("/non_valid_username", methods=["POST", "GET"])
def non_valid_username():
    return render_template("non_valid_username.html")


@app.route("/load_user")
def load_user():
    User.get_or_create(session["username"])
    return redirect(url_for("choose_game_mode"))


@app.route("/no_savestate")
def no_savestate():
    return render_template("no_savestate.html")


@app.route("/show_savestate")
def show_savestate():
    myuser = User(session["username"])
    return render_template("show_savestate.html", myuser=myuser)


@app.route("/load_delete_savestate", methods=["POST"])
@db_decorator
def load_delete_savestate(cur):
    if request.method == "POST":
        if "delete-button" in request.form:
            session["savestate_id"] = request.form["delete-button"]
            chosen_savestate_name = request.form["savestate-name"]
            myuser = User(session["username"])
            return render_template(
                "delete_savestate_sure.html",
                myuser=myuser,
                savestate_name=chosen_savestate_name,
            )
        elif "savestate_id" in request.form:
            cur.execute(
                "SELECT * FROM savestate WHERE id = ?", (request.form["savestate_id"],)
            )
            data = cur.fetchone()
            session["savestate_id"] = data[0]
            credit_safe = int(float(data[3]))
            session["credit_safe"] = credit_safe
            session["career_profit"] = data[4]
            session["career_spins"] = data[5]
            save_game()
            return redirect(url_for("game"))
        elif "final-delete" in request.form:
            cur.execute(
                "DELETE FROM savestate WHERE id = ?", (session["savestate_id"],)
            )
            return redirect(url_for("show_savestate"))
        elif "keep-button" in request.form:
            return redirect(url_for("show_savestate"))


@app.route("/create_savestate", methods=["POST"])
def create_savestate():
    if request.method == "POST":
        myuser = User(session["username"])
        if len(myuser.current_savestates) >= 10:
            return redirect(url_for("max_savestates"))
        return render_template(
            "name_savestate.html",
            myuser=myuser,
            SAVESTATE_NAME_MAX_LENGTH=SAVESTATE_NAME_MAX_LENGTH,
        )


@app.route("/max_savestates")
def max_savestates():
    myuser = User(session["username"])
    return render_template("max_savestates.html", myuser=myuser)


@app.route("/sure_return_main", methods=["POST", "GET"])
def sure_return_main():
    if "confirm" in request.form:
        return redirect(url_for("main"))
    elif "cancel" in request.form:
        return redirect(url_for("game"))
    mysavestate = Savestate(session["savestate_id"])
    return render_template(
        "sure_return_main.html",
        credit_safe=session["credit_safe"],
        mysavestate=mysavestate,
    )


@app.route("/name_savestate", methods=["POST"])
@db_decorator
def name_savestate(cur):
    if request.method == "POST":
        if "accept" in request.form:
            # create new savestate and name it
            myuser = User(session["username"])
            if len(myuser.current_savestates) >= 10:
                return redirect(url_for("max_savestates"))
            savestate_name = request.form["savestate_name"]
            cur.execute(
                "SELECT id FROM users WHERE username = ?",
                (session["username"],),
            )
            data = cur.fetchone()
            user_id = data[0]
            cur.execute(
                "SELECT savestate.id, savestate.balance FROM users JOIN savestate ON users.id = savestate.user_id WHERE users.username = ? AND savestate.mode = ? ",
                (session["username"], session["game_mode"]),
            )
            savestates = cur.fetchall()
            if len(savestate_name) > SAVESTATE_NAME_MAX_LENGTH:
                return render_template(
                    "non_valid_savestate_name.html", savestates=savestates
                )
            try:
                credit_safe = get_starting_balance()
                cur.execute(
                    "INSERT INTO savestate (user_id, mode, name, balance) VALUES (?,?,?,?)",
                    (user_id, session["game_mode"], savestate_name, credit_safe),
                )
                return redirect(url_for("show_savestate"))
            except mariadb.IntegrityError:
                return render_template(
                    "non_valid_savestate_name.html", savestates=savestates
                )
        elif "cancel" in request.form:
            return redirect(url_for("show_savestate"))


@app.route("/shop")
def open_shop():
    return render_template(
        "shop.html", shop=Shop.store, credit_safe=session["credit_safe"]
    )


@app.route("/update_state", methods=["POST"])
def update_state():
    data = request.get_json()
    state = data.get("state")
    slug = data.get("slug")
    mysavestate = Savestate(session["savestate_id"])
    item = mysavestate.get_item_by_slug(slug)
    if item and hasattr(item, "active"):
        item.active = state
        item.save_to_db(data.get("id"))
        return jsonify({"status": "success", "slug": slug, "state": state})
    return jsonify(
        {"status": "error", "slug": slug, "message": "item not found in inventory"}
    )


@app.route("/buy_item", methods=["POST"])
def buy_item():
    if request.method == "POST":
        if "buy" in request.form:
            mysavestate = Savestate(session["savestate_id"])
            item_slug = request.form.get("item_slug")
            item_class = globals()[item_slug]
            session["item_slug"] = item_class.slug
            session["item_price"] = item_class.price
            for item in mysavestate.items:
                if session["item_slug"] == item.slug:
                    return redirect(url_for("item_already_bought"))
            return render_template(
                "buy_item_sure.html",
                item_name=item_class.name,
                item_img_file=item_class.img_file,
            )


@app.post("/buy_item_sure")
def buy_item_sure():
    if "accept" in request.form:
        if session["credit_safe"] > session["item_price"]:
            item_class = globals()[session["item_slug"]]
            item = item_class()
            session["credit_safe"] -= item.price
            save_game()
            return redirect(url_for("open_shop"))
        else:
            return redirect(url_for("not_enough_money_shop"))
    elif "decline" in request.form:
        return redirect(url_for("open_shop"))
    else:
        return "missing form value", 400


@app.route("/item_already_bought")
def item_already_bought():
    return render_template(
        "item_already_bought.html",
        shop=Shop.store,
        credit_safe=session["credit_safe"],
    )


@app.route("/not_enough_money_shop")
def not_enough_money_shop():
    return render_template(
        "not_enough_money_shop.html",
        shop=Shop.store,
        credit_safe=session["credit_safe"],
    )


@db_decorator
def db_auto_create(cur):
    cur.execute(
        "CREATE TABLE IF NOT EXISTS users (id INTEGER PRIMARY KEY AUTO_INCREMENT, username TEXT NOT NULL)"
    )
    cur.execute(
        "CREATE TABLE IF NOT EXISTS savestate (id INTEGER PRIMARY KEY AUTO_INCREMENT, user_id INTEGER, FOREIGN KEY (user_id) REFERENCES users(id), mode TEXT NOT NULL, balance REAL NOT NULL DEFAULT 0, career_profit REAL NOT NULL DEFAULT 0, career_spins INTEGER NOT NULL DEFAULT 0, name TEXT NOT NULL DEFAULT' ')"
    )
    cur.execute(
        "CREATE TABLE IF NOT EXISTS items(id INTEGER PRIMARY KEY AUTO_INCREMENT, savestate_id INTEGER, FOREIGN KEY (savestate_id) REFERENCES savestate(id) ON DELETE CASCADE, item TEXT)"
    )


# functions
def calculate_profit(profit_mode):
    game_mode = session["game_mode"]
    for confs in CONFIG[game_mode][profit_mode]:
        if session["money_bet"] >= confs["threshold"]:
            profit_calculated = session["money_bet"] * confs["profit"]
    return profit_calculated


def apply_item_effects(profit_calculated):
    mysavestate = Savestate(session["savestate_id"])
    if mysavestate.items is not None:
        for item in mysavestate.items:
            if issubclass(type(item), JackpotModifier):
                profit_calculated = item.modify_jackpot(profit_calculated)
        remove_items()
    return profit_calculated


def halve_credit_safe():
    half_credit_safe = session["credit_safe"] / 2
    half_credit_safe = f"{half_credit_safe:.0f}"
    return half_credit_safe


def generate_numbers():
    mysavestate = Savestate(session["savestate_id"])
    session["credit_safe"] -= session["money_bet"]
    luck = 1
    if mysavestate.items is not None:
        for item in mysavestate.items:
            if issubclass(type(item), LuckModifier):
                luck = item.modify_luck(luck)
    diff_profits = []
    diff_numbers = []
    while luck > 0:
        numbers = generate_numbers_once()
        profit_mode = get_profit_mode(numbers)
        profit_calculated = calculate_profit(profit_mode)
        diff_numbers.append(numbers)
        diff_profits.append(profit_calculated)
        luck -= 1
    index = diff_profits.index(max(diff_profits))
    profit = diff_profits[index]
    final_profit = apply_item_effects(profit)
    final_numbers = diff_numbers[index]
    return final_profit, final_numbers


def generate_numbers_once():
    first_number = session["first_number"] = random.randint(1, 9)
    second_number = session["second_number"] = random.randint(1, 9)
    third_number = session["third_number"] = random.randint(1, 9)
    numbers = [first_number, second_number, third_number]
    return numbers


def get_profit_mode(numbers):
    if all(x == numbers[0] for x in numbers):
        if all(x == 7 for x in numbers) and session["game_mode"] != "troll":
            profit_mode = "jackpot"
        elif all(x == 7 for x in numbers) and session["game_mode"] == "troll":
            profit_mode = "jackpot_negativ"
        elif all(x == 1 for x in numbers) and session["game_mode"] == "troll":
            profit_mode = "jackpot_reverse"
        else:
            profit_mode = "triple"
    elif (
        numbers[0] == numbers[1] or numbers[0] == numbers[2] or numbers[1] == numbers[2]
    ):
        profit_mode = "double"
    else:
        profit_mode = "single"
    return profit_mode


def get_calculated_profit():
    profit_calculated, final_numbers = generate_numbers()
    session["first_number"] = final_numbers[0]
    session["second_number"] = final_numbers[1]
    session["third_number"] = final_numbers[2]
    session["profit_calculated"] = profit_calculated
    session["profit_calculated"] = round(session["profit_calculated"], 2)
    session["career_spins"] += 1
    session["credit_safe"] += session["profit_calculated"]
    session["effectiv_profit"] = session["profit_calculated"] - session["money_bet"]


def get_balance_expressions():
    if session["effectiv_profit"] >= 0:
        session["career_profit"] += session["effectiv_profit"]
        session["balance"] = "profit"
        session["balance_expression"] = "Win!"
        session["balance_expression_2"] = "won"
        session["balance_amount"] = session["effectiv_profit"]
    else:
        session["balance"] = "loss"
        session["balance_expression"] = "Loss."
        session["balance_expression_2"] = "lost"
        session["balance_amount"] = session["effectiv_profit"] * -1

    balance_amount = session["balance_amount"]
    balance_amount = round(balance_amount, 2)
    balance = session["balance"]
    for confs in PROFIT_OUTPUT[balance]:
        if session["effectiv_profit"] >= confs["threshold"]:
            session["expression"] = confs["expression"]
            break


def get_starting_balance():
    return CONFIG[session["game_mode"]]["STARTING_MONEY"]


if __name__ == "__main__":
    db_auto_create()
    app.run(debug=True, port=8080, host="0.0.0.0")
