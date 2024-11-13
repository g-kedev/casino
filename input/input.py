from config.config import BOLD, RESET


def prompt_yes_no(question):
    request = get_input(f"{question}", ["ja", "nein"])
    return request == "ja"


def get_input(question: str, options: list[str]) -> str:
    prompt = f"{question} {' '.join([f'[{opt}]' for opt in options])}:   "
    eingabe_2 = input(prompt).lower()
    if eingabe_2 not in options:
        print(
            f"Ungültige Eingabe. Bitte schreibe {', '.join(options[:-1])} oder {options[-1]}."
        )
        return get_input(question, options)
    return eingabe_2


def money_bet_request(credit_safe):
    while True:
        try:
            money_bet = float(
                input(
                    f"Du hast {BOLD}{credit_safe:,.2f}{RESET} GKcredits, wie viele möchtest du setzten?   "
                )
            )
            if money_bet > credit_safe:
                print(
                    f"Du hast nicht genug GKcredits. Du hast {BOLD}{credit_safe:,.2f}{RESET} GKcredits"
                )
            elif money_bet <= 0:
                print("Der Einsatz muss grösser als '0' sein")
            else:
                return money_bet
        except ValueError:
            print("Gib eine Zahl ein.")


# def get_multiplicator_use_request(three_time_multiplicator_uses):
#    if "3-facher Geld multiplikator" in [i.item_name for i in items_normal]:
#        return prompt_yes_no(
#            f"Willst du deinen Geld multiplikator benutzen du hast noch {three_time_multiplicator_uses} übrig."
#        )
