from config.config import BOLD, RESET, CONFIG, BACKGROUNDCOLOR_LIGHTBLACK
from input.input import get_input, prompt_yes_no
from input.save_load import save_score
import sys
import pwd
import os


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


# os.getuid gets the id of the current process, in this situation it gets the id of the person or user who's running the script.
# pwd.getpwuid gets every information that is saved in the /etc/passwd file there are informations like: Username, Home directory, Shell etc.
# pw_gecos gets the information from the gecos field, often contains the name either just the first but sometimes also the whole name, telephone contact list or other informations, it depends how it's configured
# in this case it gets the name wether its the full or just the first name, because everything behind a comma is left behind
def get_username():
    geco = pwd.getpwuid(os.getuid()).pw_gecos
    username = geco.split(",")[0]
    return username


def welcome_to_game_message(get_username):
    username = get_username()
    if not username:
        username = input("Wie heisst du?   ")
    print(
        f"{BOLD}{BACKGROUNDCOLOR_LIGHTBLACK}Hallo {username}{RESET}, Willkommen zu meinem Spiel, indem du GKcredits verdienen kannst."
    )


def admin_mode_request():
    username = get_username()
    if username == "Gregory":
        admin_mode_activation = prompt_yes_no("Willst du in den Admin modus gehen?")
        if admin_mode_activation:
            credit_safe = 1000000000000000000000
        else:
            credit_safe = 0
        return credit_safe, admin_mode_activation
