from config.config import BOLD, RESET, CONFIG
from input.input import get_input
from input.save_load import save_score
import sys


def end_option(STARTING_MONEY, credit_safe, starting_money_exists, game_mode):
    if not starting_money_exists:
        credit_safe -= STARTING_MONEY
        if credit_safe >= 0:
            print(
                f"Du hast insgesamt {BOLD}{credit_safe:,.2f}{RESET} GKcredits gewonnen."
            )
        elif credit_safe < 0:
            print(
                f"Du hast schulden im Wert von {BOLD}{credit_safe:,.2f}{RESET} GKcredits."
            )
    else:
        if credit_safe >= 0:
            print(
                f"Du hast {BOLD}{credit_safe:,.2f}{RESET} GKcredits auf deinem Konto."
            )
        elif credit_safe < 0:
            print(
                f"Du hast schulden im Wert von {BOLD}{credit_safe:,.2f}{RESET} GKcredits."
            )

    save_score(credit_safe, game_mode)
    print("Das Spiel wird beendet. Danke fürs spielen!")
    sys.exit()


def get_starting_money(game_mode):
    return CONFIG[game_mode]["STARTING_MONEY"]


def get_mode_welcome_message(game_mode):
    return CONFIG[game_mode]["mode_welcome_message"]


def get_game_mode():
    game_modes = ["normal", "hardcore", "troll"]
    return get_input(
        "Willst du den Normalen-, den Hardcore-, oder den Trollmodus starten?",
        game_modes,
    )


def add_starting_money(credit_safe, STARTING_MONEY):
    if credit_safe <= -10000:
        print("Du hast zu grosse Schulden. Das Spiel wird beendet.")
        sys.exit()
    if credit_safe <= 0:
        credit_safe += float(STARTING_MONEY)
        print(
            f"Für den Anfang leihe ich dir {BOLD}{STARTING_MONEY}{RESET} GKcredits. Viel Erfolg!"
        )
        starting_money_exists = False
    elif credit_safe > 0:
        print(f"Du hast {BOLD}{credit_safe}{RESET} GKcredits. Viel Erfolg!")
        starting_money_exists = True
    return starting_money_exists, credit_safe
