from config.config import WARNING, RESET
from input.input import prompt_yes_no


def save_score(credit_safe, game_mode):
    savefile = choosing_savefile(game_mode)
    safe_score = prompt_yes_no("Willst du deinen Punktestand speichern?")
    if safe_score and credit_safe < 0:
        safe_score = prompt_yes_no(
            "Du hast schulden, bist du sicher dass du deine GKcredits trotzdem speichern willst?"
        )
    if safe_score:
        try:
            with open(f"{savefile}", "w") as file:
                file.write(str(int(credit_safe)))
        except Exception as error:
            print(
                f"{WARNING}Fehler. Punktestand konnte nicht gespeichert werden: {error}{RESET}"
            )
        print("Der Punktestand wurde gespeichert.")
    else:
        print("Punktestand wurde nicht gespeichert.")


def loading_score(game_mode):
    load_score = prompt_yes_no("Willst du deinen letzten Punktestand laden?")
    if load_score:
        savefile = choosing_savefile(game_mode)
        try:
            with open(f"{savefile}", "r") as load_score_request:
                load_score = load_score_request.read().strip()
                credit_safe = int(load_score)
                print("Punktestand wurde erfolgreich geladen.")
        except FileNotFoundError:
            print("Es wurde kein Punktestand gefunden.")
            credit_safe = 0
    else:
        print("Punktestand wurde nicht geladen.")
        credit_safe = 0
    return credit_safe


def choosing_savefile(game_mode):
    return f"score_files/punktestand_{game_mode}.txt"
