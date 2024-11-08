from config.config import *


def get_profit_output(expression, profit_calculated, money_bet):
    effectiv_profit = profit_calculated - money_bet
    if effectiv_profit >= 0:
        print(
            f"{expression} Gewinn! Du hast einen profit von {BOLD}{effectiv_profit:,.2f}{RESET} GKcredits gemacht!"
        )
    elif effectiv_profit < 0:
        effectiv_profit_negative = effectiv_profit * -1
        print(
            f"{expression} Verlust! Du hast insgesamt {effectiv_profit_negative:,.2f} GKcredits verloren!"
        )


def calculate_profit(game_mode, profit_mode, money_bet):
    for confs in CONFIG[game_mode][profit_mode]:
        if money_bet >= confs["threshold"]:
            profit_calculated = money_bet * confs["profit"]
            return profit_calculated


def define_balance(profit_calculated):
    if profit_calculated <= 0:
        return "loss"
    return "profit"


def show_balance(profit_calculated, balance):
    for confs in PROFIT_OUTPUT[balance]:
        if profit_calculated >= confs["threshold"]:
            return confs["expression"]


def add_profit(
    credit_safe,
    profit_calculated,
    three_time_multiplicator_state,
    three_time_multiplicator_uses,
    items_normal,
):
    for i in items_normal:
        profit_calculated = i.manipulate_profit(profit_calculated)
    items_normal = [i for i in items_normal if not i.consumable]
    credit_safe += profit_calculated
    return credit_safe
