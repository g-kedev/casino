#!/usr/bin/env python3
from config.config import BACKGROUNDCOLOR_LIGHTBLACK, BOLD, RESET, items_normal
from core.game import (
    end_option,
    get_starting_money,
    add_starting_money,
    get_mode_welcome_message,
    get_game_mode,
)
from core.slotmachine import start_slotmachine
from input.input import get_input
from input.save_load import save_score, loading_score
from shop.shop import casino_shop

three_time_multiplicator_uses = 0

if __name__ == "__main__":
    print(
        f"{BACKGROUNDCOLOR_LIGHTBLACK}{BOLD}Willkommen, zu meinem Spiel, indem du GKcredits erspielen kannst.{RESET}"
    )
    game_mode = get_game_mode()
    credit_safe = loading_score(game_mode)
    mode_welcome_message = get_mode_welcome_message(game_mode)
    print(f"{mode_welcome_message}")
    STARTING_MONEY = get_starting_money(game_mode)
    starting_money_exists, credit_safe = add_starting_money(credit_safe, STARTING_MONEY)
    while True:
        intreposed_request = get_input(
            "Willst du fortfahren, das Spiel beenden, deine GKcredits anschauen, deinen Punktestand Speichern \n oder den Shop besuchen?",
            ["weiter", "end", "points", "save", "shop"],
        )
        if intreposed_request == "points":
            print(f"Du hast {BOLD}{credit_safe:,.2f}{RESET} GKcredits.")
        elif intreposed_request == "end":
            end_option(STARTING_MONEY, credit_safe, starting_money_exists, game_mode)
        elif intreposed_request == "save":
            save_score(credit_safe, game_mode)
        elif intreposed_request == "weiter":
            credit_safe = start_slotmachine(
                credit_safe, game_mode, three_time_multiplicator_uses, items_normal
            )
        elif intreposed_request == "shop":
            credit_safe, items_normal, items_bought, three_time_multiplicator_uses = (
                casino_shop(credit_safe)
            )
        else:
            print("Ungültige Eingabe.")

        # prompt credits
