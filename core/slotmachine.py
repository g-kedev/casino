from config.config import *
from input.input import money_bet_request, get_multiplicator_use_request
from core.profit import (
    calculate_profit,
    define_balance,
    show_balance,
    get_profit_output,
    add_profit,
)
import random
import sys
import time


def start_slotmachine(
    credit_safe, game_mode, three_time_multiplicator_uses, items_normal
):
    money_bet = money_bet_request(credit_safe)
    three_time_multiplicator_state = get_multiplicator_use_request(
        three_time_multiplicator_uses
    )
    credit_safe -= money_bet
    print("Los gehts!")
    first_number, second_number, third_number = randomize_numbers(CONFIG)
    profit_mode = get_profit_mode(first_number, second_number, third_number, game_mode)
    profit_calculated = calculate_profit(game_mode, profit_mode, money_bet)
    credit_safe = add_profit(
        credit_safe,
        profit_calculated,
        three_time_multiplicator_state,
        three_time_multiplicator_uses,
        items_normal,
    )
    balance = define_balance(profit_calculated)
    expression = show_balance(profit_calculated, balance)
    get_profit_output(expression, profit_calculated, money_bet)
    if credit_safe <= 0:
        print(
            f"Du hast {credit_safe} GKcredits, deswegen wird das Spiel beendet. Danke fürs Spielen!"
        )
        sys.exit()
    return credit_safe


def randomize_numbers(CONFIG):
    SPINNING_STEPS, CHANGING_SPEED = CONFIG["SPINNING_STEPS"], CONFIG["CHANGING_SPEED"]
    for _ in range(SPINNING_STEPS):
        sys.stdout.write(
            f"\r{random.randint(1, 9)} {random.randint(1, 9)} {random.randint(1, 9)}"
        )
        sys.stdout.flush()
        time.sleep(CHANGING_SPEED)
    first_number = random.randint(1, 9)
    second_number = random.randint(1, 9)
    third_number = random.randint(1, 9)
    for i in range(3):
        sys.stdout.write(
            f"\r{first_number if i >= 0 else ' '} {second_number if i >= 1 else ' '} {third_number if i >= 2 else ' '}"
        )
        sys.stdout.flush()
        time.sleep(0.5)
    print(f"\r{first_number} {second_number} {third_number}")
    return first_number, second_number, third_number


def get_equal_numbers(numbers):
    return all(x == numbers[0] for x in numbers)


def define_profit_mode(first_number, second_number, third_number):
    if get_equal_numbers([first_number, second_number, third_number]):
        profit_mode = "triple"
    elif (
        first_number == second_number
        or first_number == third_number
        or second_number == third_number
    ):
        profit_mode = "double"
    else:
        profit_mode = "single"
    return profit_mode


def get_profit_mode(first_number, second_number, third_number, game_mode):
    if game_mode == "normal":
        if first_number == second_number == third_number == 7:
            profit_mode = "jackpot"
        profit_mode = define_profit_mode(first_number, second_number, third_number)
    elif game_mode == "hardcore":
        if first_number == second_number == third_number == 7:
            profit_mode = "jackpot"
        profit_mode = define_profit_mode(first_number, second_number, third_number)
    elif game_mode == "troll":
        if first_number == second_number == third_number == 7:
            profit_mode = "jackpot_negativ"
        elif (
            first_number != second_number
            and first_number != third_number
            and second_number != third_number
            and first_number + second_number + third_number <= 12
        ):
            profit_mode = "jackpot_reversed"
        else:
            profit_mode = define_profit_mode(first_number, second_number, third_number)
    return profit_mode
