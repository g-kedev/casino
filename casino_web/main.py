from flask import Flask, render_template, redirect, url_for, session, request  # type: ignore
from dotenv import load_dotenv  # type: ignore
from static.config import CONFIG, PROFIT_OUTPUT
from abc import ABC, abstractmethod
from functools import wraps
import json
import random
import os
import math
import mariadb # type: ignore
import re

load_dotenv()

DB_PATH = os.path.join(os.path.dirname(__file__), "databases/user_info.db")

app = Flask(__name__)
SECRET_KEY = os.getenv("SECRET_KEY")
app.config["SECRET_KEY"] = SECRET_KEY

mariadb_password=os.getenv("MARIADB_USER_PASSWORD")

# decorators
def db_decorator(func):
    @wraps(func)
    def wrapper_func(*args, **kwargs):
        try:
            connection = mariadb.connect(
                user="Casino",
                password=mariadb_password,
                host="127.0.0.1",
                port=3306,
                database="Casino",
                autocommit=True
            )
        except mariadb.Error as error:
            print(f"Error connecting to MariaDB Platform: {error}")
            raise error
        cur = connection.cursor()
        result = func(cur, *args, **kwargs)
        return result

    return wrapper_func


def db_decorator_class(func):
    @wraps(func)
    def wrapper_func(self, *args, **kwargs):
        try:
            connection = mariadb.connect(
                user="Casino",
                password=mariadb_password,
                host="192.0.2.1",
                port=3306,
                database="Casino"
            )
        except mariadb.Error as error:
            print(f"Error connecting to MariaDB Platform: {error}")
        cur = connection.cursor()
        result = func(cur, self, *args, **kwargs)
        return result

    return wrapper_func


# classes
class Item(ABC):
    def __init__(self, id=None):
        self.id = id
        if id is not None:
            self.load_from_db()

    def as_dict(self):
        return {}

    @db_decorator_class
    def save_to_db(self, cur):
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
        json_str = cur.execute(
            "SELECT item FROM items WHERE id = ?", (self.id,)
        ).fetchone()
        item_dict = json.loads(json_str[0])
        self.slug = item_dict["slug"]
        return item_dict


class User:
    def __init__(self, id, username):
        self.id = id
        self.name = username

    @staticmethod
    @db_decorator
    def get_or_create(cur, username):
        cur.execute("SELECT username, id FROM users WHERE username = ?", (username,))
        user_data = cur.fetchone()
        if not user_data:
            cur.execute("INSERT INTO users (username) VALUES (?)", (username,))
            id = cur.lastrowid
        else:
            id = user_data[1]
        return User(id, username)


class Savestate:
    @db_decorator_class
    def __init__(self, cur, id):
        self.id = id
        result = cur.execute(
            "SELECT id, name, balance FROM savestate WHERE id = ?", (self.id,)
        ).fetchone()
        self.name = result[1]
        self.balance = result[2]
        self.items = list(self._load_items())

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
        results = cur.execute(
            "SELECT id, item FROM items WHERE savestate_id = ?", (self.id,)
        )
        for record in results:
            item_id = record[0]
            item_dict = json.loads(record[1])
            # {"slug": "GoldenTicket", "charge": 2}
            ItemClass = SLUG_CLASS_MAP.get(item_dict.pop("slug"), None)
            # ItemClass = GoldenTicket
            if ItemClass:
                item = ItemClass(item_id, **item_dict)
                # item = GoldenTicket(item_id, **item_dict)
                yield item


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

    def __init__(self, multiplier=None):
        super().__init__()

        if multiplier is not None:
            self.multiplier = multiplier

    @db_decorator
    def modify_jackpot(cur, self, original: float) -> float:
        x = hasattr(self, "charges")
        if x:
            if self.charges == 0:
                cur.execute(
                    "SELECT id, item FROM items WHERE savestate_id = ?",
                    (session["savestate_id"]),
                )
                items = cur.fetchall()
                for item in items:
                    item_id = item[0]
                    item_json = item[1]
                    item_data = json.loads(item_json)
                    item_name = item_data.get("slug")
                    if item_name == self:
                        cur.execute("DELETE FROM items WHERE id = ?", (item_id))
                        return original
            self.charges -= 1
        return original * self.multiplier


class GoldenStatue(JackpotMultiplier):
    multiplier = 2.5
    price = 1000000
    img_file = "golden_statue.png"
    name = "Golden Statue"
    description = "+150% Money Multiplier"
    slug = "GoldenStatue"


class GoldenTicket(JackpotMultiplier):
    multiplier = 3
    price = 150000
    charges = 3
    img_file = "three_times_multiplier_ticket.png"
    name = "3x Profit Multiplier"
    description = "+200% Money Multiplier with 3 charges "
    slug = "GoldenTicket"

    def __init__(self, id, charges):
        super().__init__(id)
        self.charges = charges

    def load_from_db(self, id) -> dict:
        properties = super().load_from_db()
        self.charges = properties["charges"]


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
}


class Shop:
    store = [
        GoldenTicket,
        GoldenStatue,
        Clover,
        VIPMembership,
        WeakLuckCharm,
        StrongLuckCharm,
        GoldenToilet,
    ]


# flask routes
@app.route("/")
def main():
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
    return render_template("game.html", credit_safe=session["credit_safe"])


@app.route("/reset")
def reset_credits():
    session["credit_safe"] = 0
    return render_template("game.html", credit_safe=session["credit_safe"])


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


@app.route("/options_game")
def options_game():
    return render_template("options_game.html", user_name=session["username"])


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
    return redirect(url_for("random_numbers"))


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
        balance_expression_2=session["balance_expression_2"],
    )


@app.route("/career_stats")
def career_stats():
    return render_template(
        "career_stats.html",
        career_spins=session["career_spins"],
        career_profit=session["career_profit"],
    )


@app.route("/load_score", methods=["POST"])
@db_decorator
def load_score(cur):
    if request.method == "POST":
        if "continue-button" in request.form:
            return redirect(url_for("game"))

        if "normal-button" in request.form:
            session["game_mode"] = "normal"

        elif "hardcore-button" in request.form:
            session["game_mode"] = "hardcore"

        elif "troll-button" in request.form:
            session["game_mode"] = "troll"
        cur.execute(
            "SELECT savestate.id, savestate.balance, savestate.name FROM users JOIN savestate ON users.id = savestate.user_ID WHERE users.username = ? AND savestate.mode = ? ",
            (session["username"], session["game_mode"]),
        )
        savestates = cur.fetchall()
    return render_template("show_savestate.html", savestates=savestates)


@app.route("/save_score")
@db_decorator
def save_score(cur):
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
    User.get_or_create(session["username"])
    return redirect(url_for("choose_game_mode"))


@app.route("/no_savestate")
def no_savestate():
    return render_template("no_savestate.html")


@app.route("/show_savestate")
def show_savestate():
    return render_template("show_savestate.html")


@app.route("/load_delete_savestate", methods=["POST"])
@db_decorator
def load_delete_savestate(cur):
    if request.method == "POST":
        if "delete-button" in request.form:
            session["savestate_id"] = request.form["savestate"]
            cur.execute(
                "SELECT savestate.id, savestate.balance, savestate.name FROM users JOIN savestate ON users.id = savestate.user_ID WHERE users.username = ? AND savestate.mode = ? ",
                (session["username"], session["game_mode"]),
            )
            savestates = cur.fetchall()
            cur.execute(
                "SELECT name FROM savestate WHERE id = ?",
                (session["savestate_id"],),
            )
            savestate_name = cur.fetchone()
            return render_template(
                "delete_savestate_sure.html",
                savestates=savestates,
                savestate_name=savestate_name[0],
            )
        elif "savestate" in request.form:
            cur.execute(
                "SELECT * FROM savestate WHERE id = ?", (request.form["savestate"],)
            )
            data = cur.fetchone()
            session["savestate_id"] = data[0]
            session["credit_safe"] = data[3]
            session["career_profit"] = data[4]
            session["career_spins"] = data[5]
            return redirect(url_for("game"))
        elif "final-delete" in request.form:
            cur.execute(
                "DELETE FROM savestate WHERE id = ?", (session["savestate_id"],)
            )
            cur.execute(
                "SELECT savestate.id, savestate.balance, savestate.name FROM users JOIN savestate ON users.id = savestate.user_ID WHERE users.username = ? AND savestate.mode = ? ",
                (session["username"], session["game_mode"]),
            )
            savestates = cur.fetchall()
            return render_template("show_savestate.html", savestates=savestates)
        elif "keep-button" in request.form:
            cur.execute(
                "SELECT savestate.id, savestate.balance, savestate.name FROM users JOIN savestate ON users.id = savestate.user_ID WHERE users.username = ? AND savestate.mode = ? ",
                (session["username"], session["game_mode"]),
            )
            savestates = cur.fetchall()
            return render_template("show_savestate.html", savestates=savestates)
        else:
            ...


@app.route("/test")
def test():
    return render_template("test.html")


@app.route("/create_savestate", methods=["POST"])
@db_decorator
def create_savestate(cur):
    if request.method == "POST":
        cur.execute(
            "SELECT savestate.id, savestate.balance, savestate.name FROM users JOIN savestate ON users.id = savestate.user_ID WHERE users.username = ? AND savestate.mode = ? ",
            (session["username"], session["game_mode"]),
        )
        savestates = cur.fetchall()
        return render_template("name_savestate.html", savestates=savestates)


@app.route("/name_savestate", methods=["POST"])
@db_decorator
def name_savestate(cur):
    if request.method == "POST":
        if "accept" in request.form:
            # create new savestate and name it
            savestate_name = request.form["savestate_name"]
            cur.execute(
                "SELECT id FROM users WHERE username = ?",
                (session["username"],),
            )
            data = cur.fetchone()
            user_ID = data[0]
            cur.execute(
                "SELECT savestate.id, savestate.balance FROM users JOIN savestate ON users.id = savestate.user_ID WHERE users.username = ? AND savestate.mode = ? ",
                (session["username"], session["game_mode"]),
            )
            savestates = cur.fetchall()
            try:
                cur.execute(
                    "INSERT INTO savestate (user_ID, mode, name) VALUES (?,?,?)",
                    (user_ID, session["game_mode"], savestate_name),
                )
                return render_template("show_savestate.html", savestates=savestates)
            except mariadb.IntegrityError:
                return render_template(
                    "non_valid_savestate_name.html", savestates=savestates
                )
        elif "cancel" in request.form:
            cur.execute(
                "SELECT savestate.id, savestate.balance, savestate.name FROM users JOIN savestate ON users.id = savestate.user_ID WHERE users.username = ? AND savestate.mode = ? ",
                (session["username"], session["game_mode"]),
            )
            savestates = cur.fetchall()
            return render_template("show_savestate.html", savestates=savestates)


@app.route("/shop")
def open_shop():
    return render_template(
        "shop.html", shop=Shop.store, credit_safe=session["credit_safe"]
    )


@app.route("/buy_item", methods=["POST"])
def buy_item():
    if request.method == "POST":
        if "buy" in request.form:
            item_slug = request.form.get("item_slug")
            item_obj = globals()[item_slug]
            item = item_obj()
            session["item_slug"] = item_slug
            session["item_name"] = item.name
            session["item_price"] = item.price
            try:
                session["item_charges"] = item.charges
            except AttributeError:
                session["item_charges"] = False
            return render_template(
                "buy_item_sure.html", item_name=item.name, item_img_file=item.img_file
            )


@app.post("/buy_item_sure")
@db_decorator
def buy_item_sure(cur):
    mysavestate = Savestate(session["savestate_id"])
    if "accept" in request.form:
        if session["credit_safe"] > session["item_price"]:
            for item in mysavestate.items:
                if session["item_slug"] == item.slug:
                    return render_template(
                        "item_already_bought.html",
                        shop=Shop.store,
                        credit_safe=session["credit_safe"],
                    )
            session["credit_safe"] -= session["item_price"]
            if session["item_charges"]:
                item_json = json.dumps(
                    {
                        "slug": session["item_slug"],
                        "charges": session["item_charges"],
                    }
                )
            else:
                item_json = json.dumps({"slug": session["item_slug"]})
            cur.execute(
                "INSERT INTO items (savestate_id, item) VALUES(?, ?)",
                (
                    session["savestate_id"],
                    item_json,
                ),
            )
            return redirect(url_for("open_shop"))
        else:
            return render_template("not_enough_money.html")
    elif "decline" in request.form:
        return redirect(url_for("open_shop"))
    else:
        return "missing form value", 400


@db_decorator
def db_auto_create(cur):
    cur.execute(
        "CREATE TABLE IF NOT EXISTS users (id INTEGER PRIMARY KEY AUTO_INCREMENT, username TEXT NOT NULL)"
    )
    cur.execute(
        "CREATE TABLE IF NOT EXISTS savestate (id INTEGER PRIMARY KEY AUTO_INCREMENT, user_id INTEGER, FOREIGN KEY (user_id) REFERENCES users(id), mode TEXT NOT NULL, balance REAL NOT NULL DEFAULT 0, career_profit REAL NOT NULL DEFAULT 0, career_spins INTEGER NOT NULL DEFAULT 0, name TEXT NOT NULL DEFAULT' ')"
    )
    cur.execute(
        "CREATE TABLE IF NOT EXISTS items(id INTEGER PRIMARY KEY AUTO_INCREMENT, savestate_id INTEGER, FOREIGN KEY (savestate_id) REFERENCES savestate(id), item TEXT)"
    )


# functions
def calculate_profit(profit_mode):
    my_savestate = Savestate(session["savestate_id"])
    game_mode = session["game_mode"]
    for confs in CONFIG[game_mode][profit_mode]:
        if session["money_bet"] >= confs["threshold"]:
            profit_calculated = session["money_bet"] * confs["profit"]
    if my_savestate.items is not None:
        for item in my_savestate.items:
            if issubclass(type(item), JackpotModifier):
                profit_calculated = item.modify_jackpot(profit_calculated)
    return profit_calculated


def halve_credit_safe():
    half_credit_safe = session["credit_safe"] / 2
    half_credit_safe = f"{half_credit_safe:.0f}"
    return half_credit_safe


def generate_numbers():
    my_savestate = Savestate(session["savestate_id"])
    session["credit_safe"] -= session["money_bet"]
    luck = 1
    if my_savestate.items is not None:
        for item in my_savestate.items:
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
    final_profit = diff_profits[index]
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


if __name__ == "__main__":
    db_auto_create()
    app.run(debug=True, port=5000, host="0.0.0.0")
