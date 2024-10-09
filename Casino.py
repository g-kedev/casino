#!/usr/bin/env python3

import random
import time
import sys

game_mode = None
profit_mode = None
RESET = '\033[0m' 
BOLD = '\033[1m'
UNDERLINE = '\033[4m'
BACKGROUNDCOLOR_LIGHTBLACK = '\033[48;5;235m'
WARNING = '\033[93m'
FAIL = '\033[91m'

SPINNING_STEPS = 10
CHANGING_SPEED = 0.1
STARTING_MONEY = 10000
STARTING_MONEY_HARDCORE = 100000
STARTING_MONEY_TROLL = 2000
credit_safe = 0


#maybe you could also create some new calculation if the 3 numbers added up equal more than 16 the profit will be higher and if not then the profit will be lower

CONFIG = {
    "normal": {
        "savefile": {"punktestand_normal.txt"}, 
         "jackpot": [
              {"threshold" : 0, "profit": 1000000000000000000}
         ],
        "triple": [
            { "threshold": 5000, "profit": 500 },
            { "threshold": 1000, "profit": 150 },
            { "threshold":  500, "profit": 100 },
            { "threshold":    0, "profit":  50 },
        ],
        "double": [
            { "threshold": 5000, "profit":  15 },
            { "threshold": 1000, "profit":   7 },
            { "threshold":  500, "profit":   5 },
            { "threshold":    0, "profit":   2 },
        ],
        "single": [
            { "threshold":    0, "profit": 0.12 },
        ]
    },
    "hardcore": {
        "savefile": "punktestand_hardcore.txt", 
         "jackpot": [
              {"threshold" : 0, "profit": 1000000000000000000}
         ],
        "triple": [
            { "threshold": 500000, "profit": 1000000 },
            { "threshold": 100000, "profit":  500000 },
            { "threshold":  20000, "profit":   50000 },
            { "threshold":      0, "profit":   10000 },
        ],
        "double": [
            { "threshold": 500000, "profit": 45 },
            { "threshold": 100000, "profit": 20 },
            { "threshold":  20000, "profit": 10 },
            { "threshold":      0, "profit": 5 },
        ],
        "single" : [
            { "threshold": 500000, "profit": -0.75 },
            { "threshold": 100000, "profit": -0.85 },
            { "threshold":  20000, "profit": -0.95 },
            { "threshold":      0, "profit": -1.5 },
            #negativ win it takes the "profit" from the credit safe addtionaly to the money bet to create an even bigger loss
        ],
    },
    "troll": {
        "savefile": "punktestand_troll.txt", 
         "jackpot_negativ": [
              {"threshold" : 0, "profit": -1000000000000000}
              #negativ win it takes the "profit" from the credit safe addtionaly to the money bet to create an even bigger loss
         ],
       "triple": [
            { "threshold": 5000,"profit": -500 },
            { "threshold": 1000,"profit": -150 },
            { "threshold": 500, "profit":  -100 },
            { "threshold": 0,   "profit":    -50 },
            #negativ win it takes the "profit" from the credit safe addtionaly to the money bet to create an even bigger loss
        ],
        "double": [
            { "threshold": 5000, "profit": -2500 },
            { "threshold": 1000, "profit": -1000 },
            { "threshold": 500,  "profit": -500 },
            { "threshold": 0,    "profit": -250 },
            #at the biggest money bet it takes the "profit" from the credit safe addtionaly to the money bet to create an even bigger loss
        ],
        "jackpot_reversed": [
             {"threshold": 0, "profit": 1000000000000000000}
        ],
        "single" : [
            { "threshold": 5000, "profit": 100000 },
            { "threshold": 1000, "profit": 50000 },
            { "threshold": 500,  "profit": 10000 },
            { "threshold": 0,    "profit": 5000 },
        ]
    }
}

PROFIT_OUTPUT = {
    "profit":[
        {"threshold":1000000000,  "expression": "Astronomischer"},
        {"threshold":100000000,  "expression": "Gigantischer"},
        {"threshold":10000000,  "expression":"Unglaublicher"},
        {"threshold":1000000,  "expression":"Legendärer"},
        {"threshold":500000,  "expression":"Grandioser"},
        {"threshold":250000,  "expression":"Extrem grosser"},
        {"threshold":100000,  "expression":"Sehr grosser"},
        {"threshold":50000,  "expression":"Grosser"},
        {"threshold":10000,  "expression":"Mittelgrosser"},
        {"threshold":5000,  "expression":"Kleiner"},
        {"threshold":1000,  "expression":"Sehr kleiner"},
        {"threshold":100,  "expression":"Extrem kleiner"},
        {"threshold":0,  "expression":"Minimaler"}
    ],
    "loss":[
        {"threshold":0,  "expression":"Minimaler"},
        {"threshold":-100,  "expression":"Extrem kleiner"},
        {"threshold":-1000,  "expression":"Sehr kleiner"},
        {"threshold":-5000,  "expression":"Kleiner"},
        {"threshold":-10000,  "expression":"Mittelgrosser"},
        {"threshold":-50000,  "expression":"Grosser"},
        {"threshold":-100000,  "expression":"Sehr grosser"},
        {"threshold":-250000,  "expression":"Extrem grosser"},
        {"threshold":-500000,  "expression":"Grandioser"},
        {"threshold":-1000000,  "expression":"Legendärer"},
        {"threshold":-10000000,  "expression":"Unglaublicher"},
        {"threshold":-100000000,  "expression": "Gigantischer"},
        {"threshold":-1000000000,  "expression": "Astronomischer"},
    ]
}


def calculate_profit(game_mode, profit_mode, money_bet):
    for confs in CONFIG[game_mode][profit_mode]:
        if money_bet >= confs["threshold"]:
            profit_calculated = money_bet * confs["profit"]
            return profit_calculated

def randomize_numbers():
    for _ in range(SPINNING_STEPS):
        sys.stdout.write(f"\r{random.randint(1, 9)} {random.randint(1, 9)} {random.randint(1, 9)}")
        sys.stdout.flush()
        time.sleep(CHANGING_SPEED)

    first_number = random.randint( 1, 9)
    second_number = random.randint( 1, 9)
    third_number = random.randint( 1, 9)
    for i in range(3):
        sys.stdout.write(f"\r{first_number if i >= 0 else ' '} {second_number if i >= 1 else ' '} {third_number if i >= 2 else ' '}")
        sys.stdout.flush()
        time.sleep(0.5)
    print(f"\r{first_number} {second_number} {third_number}")
    return first_number, second_number, third_number

def money_bet_request(credit_safe):
    while True:
        try:
            money_bet = float(input(f"Du hast {BOLD}{credit_safe:,.2f}{RESET} GKcredits, wie viele möchtest du setzten?   "))
            if money_bet > credit_safe:
                print(f"Du hast nicht genug GKcredits. Du hast {BOLD}{credit_safe:,.2f}{RESET} GKcredits")
            elif money_bet <= 0:
                print(f" Der Einsatz muss grösser als '0' sein")
            else:
                return money_bet 
        except ValueError:
            print("Gib eine Zahl ein.")

def get_profit_mode(first_number, second_number, third_number):
    if game_mode == "normal":
        if first_number == second_number == third_number == 7:
            profit_mode = "jackpot"
        elif first_number == second_number == third_number:
            profit_mode = "triple"
        elif first_number == second_number or first_number == third_number or second_number == third_number:
            profit_mode = "double"
        else:
            profit_mode = "single"

    elif game_mode == "hardcore":
        if first_number == second_number == third_number == 7:
            profit_mode = "jackpot"
        elif first_number == second_number == third_number:
            profit_mode = "triple"
        elif first_number == second_number or first_number == third_number or second_number == third_number:
            profit_mode = "double"
        else:
            profit_mode = "single"

    elif game_mode == "troll":
        if first_number == second_number == third_number == 7:
            profit_mode = "jackpot_negativ"
        elif first_number == second_number == third_number:
            profit_mode = "triple"
        elif first_number == second_number or first_number == third_number or second_number == third_number:
            profit_mode = "double"
        elif first_number != second_number and first_number != third_number and second_number != third_number and first_number + second_number + third_number <= 12:
            profit_mode = "jackpot_reversed"
        else:
            profit_mode = "single"
    return profit_mode   

def define_balance(profit_calculated):
    if profit_calculated <= 0:
        return "loss"
    return "profit"

def show_balance(profit_calculated, balance):
    for confs in PROFIT_OUTPUT[balance]:
        if profit_calculated >= confs["threshold"]:
            return confs["expression"]

def prompt_yes_no():
    while True:
        request = input("Willst du deinen letzten Punktestand laden? [ja] [nein]   ")
        if request == "ja":
            return True     
        elif request == "nein":
            return False
        print("Ungültige Eingabe.")


def loading_score():
    load_score = prompt_yes_no()
    if load_score:
        savefile = choosing_savefile(game_mode)
        with open(f"{savefile}", "r") as load_score_request:
            load_score = load_score_request.read().strip()
            credit_safe = int(load_score)
            time.sleep(0)
            print(f"Punktestand wurde geladen, du hast {credit_safe} GKcredits.")

    else:
        time.sleep(0)
        print("Punktestand wurde nicht geladen.")
        credit_safe = 0
    return credit_safe


def choosing_savefile(game_mode):
    return CONFIG[game_mode]["savefile"]

print(f"{BACKGROUNDCOLOR_LIGHTBLACK}{BOLD}Willkommen, zu meinem Spiel, indem du GKcredits erspielen kannst.{RESET}")
time.sleep(3)









while True:
    game_mode_selection = input(f"Willst du den Normalen-, den Hardcore-, oder den Trollmodus starten? \n [normal] [hardcore] [troll]   ").lower() 
    game_mode = game_mode_selection
    if game_mode_selection == "normal":
        while True:
            balance = None
            profit= 0
            loss = 0
            time.sleep(0)        

            credit_safe = loading_score()

            print(f"{BOLD}{BACKGROUNDCOLOR_LIGHTBLACK}Hallo, du befindest dich im normalen Modus, \nverdiene dir GKcredits und werde reich.{RESET}")

            time.sleep(0)

            if credit_safe <= -10000:
                print("Du hast zu grosse Schulden. Das Spiel wird beendet.")
                sys.exit()
            if credit_safe <= 0: 
                credit_safe += STARTING_MONEY
                print(f"Für den Anfang leihe ich dir {BOLD}10000{RESET} GKcredits. Viel Erfolg!{RESET}")
                starting_money_existence = False

            elif credit_safe > 0:
                print(f"Du hast{BOLD}{credit_safe}{RESET} GKcredits. Viel Erfolg!")
                starting_money_existence = True

            time.sleep(0)

            def get_input(prompt: str, options: list[str]) -> str:
                eingabe_2 = input(prompt).lower()   
                if eingabe_2 not in options:
                        print(f"Ungültige Eingabe. Bitte schreibe {', '.join(options[:-1])} oder {options[-1]}.")
                        return get_input(prompt, options)
                return eingabe_2

            if __name__ == "__main__":

                eingabe_1 = get_input(f"Schreibe 'start' um das Spiel zu beginnen :   ", ["start", "weiter"])
                while True:

                    profit = 0
                    balance = None
                    profit_calculated = 0
                    money_bet = 0

                    money_bet = money_bet_request(credit_safe)

                    credit_safe -= money_bet   
                    print("Los gehts!")
                    time.sleep(0) 

                    first_number, second_number, third_number = randomize_numbers()

                    profit_mode = get_profit_mode(first_number, second_number, third_number)

                    profit_calculated = calculate_profit(game_mode, profit_mode, money_bet)

                    credit_safe += profit_calculated  

                    balance = define_balance(profit_calculated)

                    expression = show_balance(profit_calculated, balance)

                    effectiv_profit = profit_calculated - money_bet
                    if effectiv_profit >= 0:
                        print(f"{expression} Gewinn! Du hast einen profit von {BOLD}{effectiv_profit:,.2f}{RESET} GKcredits gemacht!")
                    elif effectiv_profit < 0:
                        print(f"{expression} Verlust! Du hast insgesamt {effectiv_profit:,.2f} GKcredits verloren!")

                    if credit_safe <= 0:
                        print(f"Du hast {credit_safe} GKcredits, deswegen wird das Spiel beendet. Danke fürs Spielen!")
                        sys.exit()

                    eingabe_2 = get_input(f"Schreibe 'end' um das Spiel zu beenden, 'weiter' um weiterzuspielen \noder 'points' um deine GKcredits zu sehen: ",["end","points","weiter"])
                    if eingabe_2 == "points":
                                print (f"Du hast {BOLD}{credit_safe:,.2f}{RESET} GKcredits")
                    elif eingabe_2 == "end":
                            if starting_money_existence == False:
                                credit_safe -= STARTING_MONEY
                                if credit_safe >= 0:
                                    print(f"Du hast {BOLD}{credit_safe:,.2f}{RESET} GKcredits gewonnen.")

                                elif credit_safe < 0:
                                    print(f"Du hast schulden im Wert von {BOLD}{credit_safe:,.2f}{RESET} GKcredits.")
                            elif starting_money_existence == True:
                                if credit_safe >= 0:
                                    print(f"Du hast {BOLD}{credit_safe:,.2f}{RESET} GKcredits gewonnen.")

                                elif credit_safe < 0:
                                    print(f"Du hast schulden im Wert von {BOLD}{credit_safe:,.2f}{RESET} GKcredits.")
                            while True:
                                safe_score = input ("Willst du deinen Punktestand speichern? [ja] [nein]   ")

                                if safe_score == "ja" :
                                    if credit_safe >= 0:
                                        print(f"Punktestand wurde gespeichert. Danke fürs spielen!")
                                        file = open("punktestand_normal.txt", "w")
                                        file.write(str(int(credit_safe)))
                                        file.close()
                                        sys.exit()
                                        
                                    elif credit_safe < 0:
                                        make_sure_to_safe = input("Du hast schulden, bist du sicher dass du deine GKcredits trotzdem speichern willst? \n[ja] [nein]   ").lower()
                                        if make_sure_to_safe == "ja":
                                            print("Der Punktestand wurde gespeichert. Danke fürs spielen!")
                                            file = open("punktestand_normal.txt", "w")
                                            file.write(str(int(credit_safe)))
                                            file.close()
                                            sys.exit()
                                        
                                        
                                        elif make_sure_to_safe == "nein":
                                            sys.exit()
                                        
                                        else:
                                            print("Ungültige Eingabe.")
                                    

                                elif safe_score == "nein":
                                        print("Punktestand wurde nicht gespeichert. Danke fürs spielen!")
                                        sys.exit()
                                else:
                                    print("Ungültige Eingabe.")
                        
                    elif eingabe_2 == "weiter": 
                        continue






















    elif game_mode_selection == "hardcore":
        while True:

            credit_safe = loading_score()

            time.sleep(2)        

            print(f"{BOLD}{BACKGROUNDCOLOR_LIGHTBLACK}Willkommen zum {FAIL}hardcore Modus.{RESET}{BOLD}{BACKGROUNDCOLOR_LIGHTBLACK} Gewinne viel oder verliere alles!{RESET}")

            time.sleep(2)

            if credit_safe <= -2000:
                print("Du hast zu grosse Schulden. Das Spiel wird beendet.")
                sys.exit()
            if credit_safe <= 0: 
                credit_safe += STARTING_MONEY_HARDCORE
                print(f"Für den Anfang leihe ich dir {BOLD}100000{RESET} GKcredits. Versuch nicht Bankrott zu gehen.")
                starting_money_existence = False

            elif credit_safe > 0:
                print(f"Du hast{BOLD}{credit_safe}{RESET} GKcredits. Versuch nicht Bankrott zu gehen.")
                starting_money_existence = True

            time.sleep(2.5)

            def get_input(prompt: str, options: list[str]) -> str:
                eingabe_2 = input(prompt).lower()   
                if eingabe_2 not in options:
                        print(f"Ungültige Eingabe. Bitte schreibe {', '.join(options[:-1])} oder {options[-1]}.")
                        return get_input(prompt, options)
                return eingabe_2


            eingabe_1 = get_input(f"Schreibe 'start' und drück Enter um zu Spielen :   ", ["start", "weiter"])
            while True:

                
                profit_calculated = 0
                money_bet = 0

                money_bet = money_bet_request(credit_safe)
                            
                credit_safe -= money_bet
                print("Los gehts!")
                time.sleep(0) 

                first_number, second_number, third_number = randomize_numbers()

                profit_mode = get_profit_mode(first_number, second_number, third_number)

                profit_calculated = calculate_profit(game_mode, profit_mode, money_bet)

                credit_safe += profit_calculated  

                balance = define_balance(profit_calculated)

                expression =  show_balance(profit_calculated, balance)

                effectiv_profit = profit_calculated - money_bet
                if profit_calculated >= 0:
                    print(f"{expression} Gewinn! Du hast einen profit von {BOLD}{effectiv_profit}{RESET} GKcredits gemacht!")
                elif profit_calculated < 0:
                    print(f"{expression} Verlust! Du hast insgesamt {BOLD}{effectiv_profit}{RESET} GKcredits verloren!")

                if credit_safe <= 0:
                    print(f"Du hast {credit_safe} GKcredits, deswegen wird das Spiel beendet. Danke fürs spielen!")
                    sys.exit()

                eingabe_2 = get_input(f"Schreibe 'end' um das Spiel zu beenden, 'weiter' um weiterzuspielen \noder 'points' um deine GKcredits zu sehen: ",["end","points","weiter"])
                if eingabe_2 == "points":
                        print (f"Du hast {BOLD}{credit_safe:,.2f}{RESET} GKcredits")

                elif eingabe_2 == "end":
                        if starting_money_existence == False:
                            credit_safe -= STARTING_MONEY_HARDCORE
                            if credit_safe >= 0:
                                print(f"Du hast {BOLD}{credit_safe:,.2f}{RESET} GKcredits gewonnen.")

                            elif credit_safe < 0:
                                print(f"Du hast schulden im Wert von {BOLD}{credit_safe:,.2f}{RESET} GKcredits.")
                        elif starting_money_existence == True:
                            if credit_safe >= 0:
                                print(f"Du hast {BOLD}{credit_safe:,.2f}{RESET} GKcredits gewonnen.")

                            elif credit_safe < 0:
                                print(f"Du hast schulden im Wert von {BOLD}{credit_safe:,.2f}{RESET} GKcredits.")
                        while True:
                            safe_score = input ("Willst du deinen Punktestand speichern? [ja] [nein]   ")

                            if safe_score == "ja" :
                                if credit_safe >= 0:
                                    file = open("punktestand_hardcore.txt", "w")
                                    file.write(str(int(credit_safe)))
                                    file.close()
                                    sys.exit()
                                    
                                elif credit_safe < 0:
                                    make_sure_to_safe = input("Du hast schulden, bist du sicher dass du deine GKcredits trotzdem speichern willst? \n[ja] [nein]   ").lower()
                                    if make_sure_to_safe == "ja":
                                        print("Der Punktestand wurde gespeichert. Danke fürs spielen!")
                                        file = open("punktestand_hardcore.txt", "w")
                                        file.write(str(int(credit_safe)))
                                        file.close()
                                        sys.exit()
                                    
                                    
                                    elif make_sure_to_safe == "nein":
                                        sys.exit()
                                    
                                    else:
                                        print("Ungültige Eingabe.")
                                

                            elif safe_score == "nein":
                                    print("Punktestand wurde nicht gespeichert. Danke fürs spielen!")
                                    sys.exit()
                            else:
                                print("Ungültige Eingabe.")
                    
                elif eingabe_2 == "weiter": 
                    continue



















    elif game_mode_selection == "troll":
        while True:

            credit_safe = loading_score()

            time.sleep(0)        

            print(f"{BOLD}{BACKGROUNDCOLOR_LIGHTBLACK}Du befindest dich im troll Modus, desto mehr unglück du hast, \ndesto mehr gewinnst du.{RESET}")

            time.sleep(0)

            if credit_safe <= -2000:
                print("Du hast zu grosse Schulden. Das Spiel wird beendet.")
                sys.exit()
            if credit_safe <= 0: 
                credit_safe += STARTING_MONEY_TROLL
                print(f"Für den Anfang leihe ich dir {BOLD}2000{RESET} GKcredits. Viel Erfolg!{RESET}")
                starting_money_existence = False

            elif credit_safe > 0:
                print(f"Du hast{BOLD}{credit_safe}{RESET} GKcredits. Viel Erfolg!")
                starting_money_existence = True

            time.sleep(0)

            def get_input(prompt: str, options: list[str]) -> str:
                eingabe_2 = input(prompt).lower()   
                if eingabe_2 not in options:
                        print(f"Ungültige Eingabe. Bitte schreibe {', '.join(options[:-1])} oder {options[-1]}.")
                        return get_input(prompt, options)
                return eingabe_2


            eingabe_1 = get_input(f"Schreibe 'start' und drück Enter um zu Spielen :   ", ["start", "weiter"])
            while True:
  
                profit_calculated = 0 
                money_bet = 0
                
                money_bet = money_bet_request(credit_safe)
                            
                credit_safe -= money_bet
                print("Los gehts!")
                time.sleep(0) 
                    
                first_number, second_number, third_number = randomize_numbers()

                profit_mode = get_profit_mode(first_number, second_number, third_number)
                
                profit_calculated = calculate_profit(game_mode, profit_mode, money_bet)

                credit_safe += profit_calculated
            
                balance = define_balance(profit_calculated)

                expression =  show_balance(profit_calculated, balance)

                effectiv_profit = profit_calculated - money_bet
                if profit_calculated >= 0:
                    print(f"{expression} Gewinn! Du hast einen profit von {BOLD}{effectiv_profit}{RESET} GKcredits gemacht!")
                elif profit_calculated < 0:
                    print(f"{expression} Verlust! Du hast insgesamt {effectiv_profit} GKcredits verloren!")

                if credit_safe <= 0:
                    print(f"Du hast {credit_safe} GKcredits, deswegen wird das Spiel beendet. Danke fürs spielen!")
                    sys.exit()

                eingabe_2 = get_input(f"Schreibe 'end' um das Spiel zu beenden, 'weiter' um weiterzuspielen \noder 'points' um deine GKcredits zu sehen: ",["end","points","weiter"])
                if eingabe_2 == "points":
                    print(f"Du hast {BOLD}{credit_safe:,.2f}{RESET} GKcredits")
                elif eingabe_2 == "end":
                        if starting_money_existence == False:
                            credit_safe -= STARTING_MONEY
                            if credit_safe >= 0:
                                print(f"Spiel wird beendet. Du hast {BOLD}{credit_safe:,.2f}{RESET} GKcredits gewonnen.")

                            elif credit_safe < 0:
                                print(f"Du hast schulden im Wert von {BOLD}{credit_safe:,.2f}{RESET} GKcredits.")
                        elif starting_money_existence == True:
                            if credit_safe >= 0:
                                print(f"Spiel wird beendet. Du hast {BOLD}{credit_safe:,.2f}{RESET} GKcredits gewonnen.")

                            elif credit_safe < 0:
                                print(f"Du hast schulden im Wert von {BOLD}{credit_safe:,.2f}{RESET} GKcredits.")
                        while True:
                            safe_score = input ("Willst du deinen Punktestand speichern? [ja] [nein]   ")

                            if safe_score == "ja" :
                                if credit_safe >= 0:
                                    file = open("punktestand_troll.txt", "w")
                                    file.write(str(int(credit_safe)))
                                    file.close()
                                    print("Punktestand wurde gespeichert. Danke fürs Spielen!")
                                    sys.exit()
                                    
                                elif credit_safe < 0:
                                    make_sure_to_safe = input("Du hast schulden, bist du sicher dass du deine GKcredits trotzdem speichern willst? \n[ja] [nein]   ").lower()
                                    if make_sure_to_safe == "ja":
                                        print("Der Punktestand wurde gespeichert. Danke fürs spielen!")
                                        file = open("punktestand_troll.txt", "w")
                                        file.write(str(int(credit_safe)))
                                        file.close()
                                        print("Punktestand wurde gespeichert. Danke fürs Spielen!")
                                        sys.exit()
                                    
                                    
                                    elif make_sure_to_safe == "nein":
                                        sys.exit()
                                    
                                    else:
                                        print("Ungültige Eingabe.")
                                

                            elif safe_score == "nein":
                                    print("Punktestand wurde nicht gespeichert. Danke fürs spielen!")
                                    sys.exit()
                            else:
                                print("Ungültige Eingabe.")
                    
                elif eingabe_2 == "weiter": 
                    continue
    else:
        print("Ungültige Eingabe.")