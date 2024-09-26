#!/usr/bin/env python3

import random
import time
import sys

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


print(f"{BACKGROUNDCOLOR_LIGHTBLACK}{BOLD}Willkommen, zu meinem Spiel, indem du GKcredits erspielen kannst.{RESET}")
time.sleep(3)
while True:
    modus_auswahl = input(f"Willst du den Normalen-, den Hardcore-, oder den Trollmodus starten? \n [normal] [hardcore] [troll]   ").lower() 
    if modus_auswahl == "normal":
        while True:
            profit= 0
            loss = 0
            loading_score_request = input("Willst du deinen letzten Punktestand laden? [ja] [nein]   ")
            if loading_score_request == "ja":
                with open("punktestand_normal.txt", "r") as load_score_request_normal:
                    load_score_normal = load_score_request_normal.read().strip()
                    credit_safe = int(load_score_normal)
                    time.sleep(1)
                    print(f"Punktestand wurde geladen, du hast {credit_safe} GKcredits.")

            elif loading_score_request == "nein":
                time.sleep(1)
                print("Punktestand wurde nicht geladen.")

            else:
                print("Ungültige Eingabe.")

            time.sleep(2)        

            print(f"{BOLD}{BACKGROUNDCOLOR_LIGHTBLACK}Hallo, du befindest dich im normalen Modus, \nverdiene dir GKcredits und werde reich.{RESET}")

            time.sleep(2)

            if credit_safe <= -2000:
                print("Du hast zu grosse Schulden. Das Spiel wird beendet.")
                sys.exit()
            if credit_safe <= 0: 
                credit_safe += STARTING_MONEY
                print(f"Für den Anfang gebe ich dir 10000 GKcredits. Viel Erfolg!{RESET}")
                starting_money_existence = False

            elif credit_safe > 0:
                print(f"Du hast{BOLD}{credit_safe}{RESET} GKcredits. Viel Erfolg!")
                starting_money_existence = True

            time.sleep(2)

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
                    money_bet = 0
                    while True:
                        try:
                            money_bet = float(input(f" Du hast {BOLD}{credit_safe:,.2f}{RESET} GKcredits, wie viele möchtest du setzten?   "))
                            if money_bet > credit_safe:
                                print(f" Du hast nicht genug GKcredits. Du hast {BOLD}{credit_safe:,.2f}{RESET} GKcredits")
                            elif money_bet < 0:
                                print(f" Der Einsatz muss grösser als '0' sein")

                            else: 
                                break
                        except ValueError:
                            print(f" Bitte gib eine gültige Zahl ein")

                                
                    credit_safe -= money_bet
                    print("Los gehts!")
                    time.sleep(1) 

                    first_number, second_number, third_number = randomize_numbers()
                        
                    if (first_number == second_number == third_number):
                            
                        if (first_number == second_number == third_number == 7):
                                profit = money_bet * 1000000
                                print(f"Astronomischer Gewinn!!! Du hast {BOLD}{profit}{RESET} GKcredits Gewonnen!")
                                
                        elif (first_number + second_number + third_number >= 18):
                                if money_bet >= 5000:
                                    profit = money_bet * 500
                                    print(f"Gigantischer Gewinn! Du hast {BOLD}{profit}{RESET} GKcredits gewonnen! ")
                                    

                                elif money_bet >= 1000:
                                    profit = money_bet * 150
                                    print(f"Riesiger Gewinn! Du hast {BOLD}{profit}{RESET} GKcredits gewonnen!")
                                    

                                elif money_bet >= 500:
                                    profit = money_bet * 100
                                    print(f"Massiver Gewinn! Du hast {BOLD}{profit}{RESET} GKcredits gewonnen!")
                                    

                                elif money_bet >= 0:
                                    profit = money_bet * 50
                                    print(f"Erstaunlicher Gewinn! Du hast {BOLD}{profit}{RESET} GKcredits gewonnen!")
                                    

                            
                        elif (first_number + second_number + third_number < 18):
                                if money_bet >= 5000:
                                    profit = money_bet * 15
                                    print(f"Gigantischer Gewinn! Du hast {BOLD}{profit}{RESET} GKcredits gewonnen! ")
                                    
                                elif money_bet >= 1000:
                                    profit = money_bet * 7
                                    print(f"Riesiger Gewinn! Du hast {BOLD}{profit}{RESET} GKcredits gewonnen!")
                                    

                                elif money_bet >= 500:
                                    profit = money_bet * 5
                                    print(f"Massiver Gewinn! Du hast {BOLD}{profit}{RESET} GKcredits gewonnen!")
                                    

                                elif money_bet >= 0:
                                    profit = money_bet * 2
                                    print(f"Erstaunlicher Gewinn! Du hast {BOLD}{profit}{RESET} GKcredits gewonnen!")
                                    


                    elif (first_number == second_number) or (first_number == third_number) or (second_number == third_number): 
                            if money_bet >= 5000:
                                    profit = money_bet * 15
                                    print(f"Sehr Grosser Gewinn! Du hast {BOLD}{profit}{RESET} GKcredits gewonnen! ")
                                    

                            elif money_bet >= 1000:
                                    profit = money_bet * 5
                                    print(f"Grosser Gewinn! Du hast {BOLD}{profit}{RESET} GKcredits gewonnen!")
                                    

                            elif money_bet >= 500:
                                    profit = money_bet * 3
                                    print(f"Mittelgrosser Gewinn. Du hast {BOLD}{profit}{RESET} GKcredits gewonnen!")
                                    

                            elif money_bet >= 0:
                                    profit = money_bet * 2
                                    print(f"kleiner Gewinn. Du hast {BOLD}{profit}{RESET} GKcredits gewonnen!")
                                    
                        
                    elif (first_number != second_number) and (first_number != third_number) and (second_number != third_number):
                        if first_number + second_number + third_number >= 16:
                            if money_bet >= 5000:
                                    profit = money_bet * 0.12
                                    print(f"Kleiner Gewinn. Du hast {BOLD}{profit}{RESET} GKcredits gewonnen! ")
                                    

                            elif money_bet >= 1000:
                                    profit = money_bet * 0.12
                                    print(f"Sehr kleiner Gewinn. Du hast {BOLD}{profit}{RESET} GKcredits gewonnen!")
                                    

                            elif money_bet >= 500:
                                    profit = money_bet * 0.12
                                    print(f"Extrem kleiner Gewinn. Du hast {BOLD}{profit}{RESET} GKcredits gewonnen!")
                                    

                            elif money_bet >= 0:
                                    profit = money_bet * 0.12
                                    print(f"Minimaler Gewinn! Du hast {BOLD}{BOLD}{profit}{RESET}{RESET} GKcredits gewonnen!")
                                    
                        elif(first_number + second_number + third_number < 18):
                            print("Vielleicht beim nächsten mal")                   
                
                    credit_safe += profit 
                    eingabe_2 = get_input(f"Schreibe 'end' um das Spiel zu beenden, 'weiter' um weiterzuspielen \noder 'points' um deine GKcredits zu sehen: ",["end","points","weiter"])
                    if eingabe_2 == "points":
                            if credit_safe > 0:
                                print (f"Du hast {BOLD}{credit_safe:,.2f}{RESET} GKcredits")
                            elif credit_safe <= 0:
                                print("Du hast keine GKcredits mehr, deswegen wird das Spiel beendet. Danke fürs spielen!")
                                sys.exit()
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






















    elif modus_auswahl == "hardcore":
        while True:
            loading_score_request = input("Willst du deinen letzten Punktestand laden? [ja] [nein]   ")
            if loading_score_request == "ja":
                with open("punktestand_hardcore.txt", "r") as load_score_request_hardcore:
                    load_score_hardcore = load_score_request_hardcore.read().strip()
                    credit_safe = int(load_score_hardcore)
                    time.sleep(1)
                    print(f"Punktestand wurde geladen, du hast {credit_safe} GKcredits.")

            elif loading_score_request == "nein":
                time.sleep(1)
                print("Punktestand wurde nicht geladen.")

            else:
                print("Ungültige Eingabe.")

            time.sleep(2)        

            print(f"{BOLD}{BACKGROUNDCOLOR_LIGHTBLACK}Willkommen zum {FAIL}hardcore Modus.{RESET}{BOLD}{BACKGROUNDCOLOR_LIGHTBLACK} Gewinne viel oder verliere alles!{RESET}")

            time.sleep(2)

            if credit_safe <= -2000:
                print("Du hast zu grosse Schulden. Das Spiel wird beendet.")
                sys.exit()
            if credit_safe <= 0: 
                credit_safe += STARTING_MONEY_HARDCORE
                print(f"Für den Anfang gebe ich dir 100000 GKcredits. Versuch nicht Bankrot zu gehen.{RESET}")
                starting_money_existence = False

            elif credit_safe > 0:
                print(f"Du hast{BOLD}{credit_safe}{RESET} GKcredits. Versuch nicht Bankrot zu gehen.")
                starting_money_existence = True

            time.sleep(2.5)

            def get_input(prompt: str, options: list[str]) -> str:
                eingabe_2 = input(prompt).lower()   
                if eingabe_2 not in options:
                        print(f"Ungültige Eingabe. Bitte schreibe {', '.join(options[:-1])} oder {options[-1]}.")
                        return get_input(prompt, options)
                return eingabe_2

            if __name__ == "__main__":

                eingabe_1 = get_input(f"Schreibe 'start' und drück Enter um zu Spielen :   ", ["start", "weiter"])
                while True:

                    loss = 0
                    profit = 0
                    money_bet = 0
                    while True:
                        try:
                            money_bet = float(input(f" Du hast {BOLD}{credit_safe:,.2f}{RESET} GKcredits, wie viele möchtest du setzten?   "))
                            if money_bet > credit_safe:
                                print(f" Du hast nicht genug GKcredits. Du hast {BOLD}{credit_safe:,.2f}{RESET} GKcredits")
                            elif money_bet < 0:
                                print(f" Der Einsatz muss grösser als '0' sein")

                            else: 
                                break
                        except ValueError:
                            print(f" Bitte gib eine gültige Zahl ein")

                                
                    credit_safe -= money_bet
                    print("Los gehts!")
                    time.sleep(1) 
                        

                        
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

                    if (first_number == second_number == third_number):
                            
                        if (first_number == second_number == third_number == 7):
                                profit = money_bet * 1000000000000
                                print(f"Astronomischer Gewinn!!! Du hast {BOLD}{profit}{RESET} GKcredits Gewonnen!")
                                
                        elif (first_number + second_number + third_number >= 18):
                                if money_bet >= 500000:
                                    profit = money_bet * 1000000
                                    print(f"Gigantischer Gewinn! Du hast {BOLD}{profit}{RESET} GKcredits gewonnen! ")
                                    

                                elif money_bet >= 100000:
                                    profit = money_bet * 500000
                                    print(f"Riesiger Gewinn! Du hast {BOLD}{profit}{RESET} GKcredits gewonnen!")
                                    

                                elif money_bet >= 20000:
                                    profit = money_bet * 50000
                                    print(f"Massiver Gewinn! Du hast {BOLD}{profit}{RESET} GKcredits gewonnen!")
                                    

                                elif money_bet >= 0:
                                    profit = money_bet * 10000
                                    print(f"Erstaunlicher Gewinn! Du hast {BOLD}{profit}{RESET} GKcredits gewonnen!")
                                    

                            
                        elif (first_number + second_number + third_number < 18):
                                if money_bet >= 500000:
                                    profit = money_bet * 2500
                                    print(f"Gigantischer Gewinn! Du hast {BOLD}{profit}{RESET} GKcredits gewonnen! ")
                                    
                                elif money_bet >= 100000:
                                    profit = money_bet * 1000
                                    print(f"Riesiger Gewinn! Du hast {BOLD}{profit}{RESET} GKcredits gewonnen!")
                                    

                                elif money_bet >= 20000:
                                    profit = money_bet * 300
                                    print(f"Massiver Gewinn! Du hast {BOLD}{profit}{RESET} GKcredits gewonnen!")
                                    

                                elif money_bet >= 0:
                                    profit = money_bet * 150
                                    print(f"Erstaunlicher Gewinn! Du hast {BOLD}{profit}{RESET} GKcredits gewonnen!")
                                    


                    elif (first_number == second_number) or (first_number == third_number) or (second_number == third_number): 
                            if money_bet >= 500000:
                                    profit = money_bet * 45
                                    print(f"Sehr Grosser Gewinn! Du hast {BOLD}{profit}{RESET} GKcredits gewonnen! ")
                                    

                            elif money_bet >= 100000:
                                    profit = money_bet * 20
                                    print(f"Grosser Gewinn! Du hast {BOLD}{profit}{RESET} GKcredits gewonnen!")
                                    

                            elif money_bet >= 20000:
                                    profit = money_bet * 10
                                    print(f"Mittelgrosser Gewinn. Du hast {BOLD}{profit}{RESET} GKcredits gewonnen!")
                                    

                            elif money_bet >= 0:
                                    profit = money_bet * 5
                                    print(f"Minimaler Gewinn. Du hast {BOLD}{profit}{RESET} GKcredits gewonnen!")
                                    
                        
                    elif (first_number != second_number) and (first_number != third_number) and (second_number != third_number):
                        if first_number + second_number + third_number >= 16:
                            if money_bet >= 500000:
                                    loss = money_bet * 0.1
                                    print(f"Grosser Verlust! Du hast {BOLD}{loss}{RESET} GKcredits verloren.")
                                    

                            elif money_bet >= 100000:
                                    loss = money_bet * 0.2
                                    print(f"Mittelgrosser Verlust! Du hast {BOLD}{loss}{RESET} GKcredits verloren.")
                                    

                            elif money_bet >= 20000:
                                    loss = money_bet * 0.3
                                    print(f"Kleiner Verlust. Du hast {BOLD}{loss}{RESET} GKcredits verloren.")
                                    

                            elif money_bet >= 0:
                                    loss = money_bet * 0.4
                                    print(f"Minimaler Verlust. Du hast {BOLD}{loss}{RESET} GKcredits verloren.")
                                    
                        elif(first_number + second_number + third_number < 18):
                            loss = money_bet * 1
                            print(f"Maximaler Verlust! Du hast {BOLD}{loss}{RESET} GKcredits verloren.")                   
                
                    credit_safe -= loss
                    credit_safe += profit 
                    eingabe_2 = get_input(f"Schreibe 'end' um das Spiel zu beenden, 'weiter' um weiterzuspielen \noder 'points' um deine GKcredits zu sehen: ",["end","points","weiter"])
                    if eingabe_2 == "points":
                            if credit_safe > 0:
                                print (f"Du hast {BOLD}{credit_safe:,.2f}{RESET} GKcredits")
                            elif credit_safe <= 0:
                                print("Du hast keine GKcredits mehr, deswegen wird das Spiel beendet. Danke fürs spielen!")
                                break
                    elif eingabe_2 == "end":
                            if starting_money_existence == False:
                                credit_safe -= STARTING_MONEY_HARDCORE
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



















    elif modus_auswahl == "troll":
        while True:
            loading_score_request = input("Willst du deinen letzten Punktestand laden? [ja] [nein]   ")
            if loading_score_request == "ja":
                with open("punktestand_troll.txt", "r") as load_score_request_troll:
                    load_score_troll = load_score_request_troll.read().strip()
                    credit_safe = int(load_score_troll)
                    time.sleep(1)
                    print(f"Punktestand wurde geladen, du hast {credit_safe} GKcredits.")

            elif loading_score_request == "nein":
                time.sleep(1)
                print("Punktestand wurde nicht geladen.")

            else:
                print("Ungültige Eingabe.")

            time.sleep(2)        

            print(f"{BOLD}{BACKGROUNDCOLOR_LIGHTBLACK}Du befindest dich im troll Modus, desto mehr unglück du hast, \ndesto mehr gewinnst du.{RESET}")

            time.sleep(2)

            if credit_safe <= -2000:
                print("Du hast zu grosse Schulden. Das Spiel wird beendet.")
                sys.exit()
            if credit_safe <= 0: 
                credit_safe += STARTING_MONEY_TROLL
                print(f"Für den Anfang gebe ich dir 2000 GKcredits. Viel Erfolg!{RESET}")
                starting_money_existence = False

            elif credit_safe > 0:
                print(f"Du hast{BOLD}{credit_safe}{RESET} GKcredits. Viel Erfolg!")
                starting_money_existence = True

            time.sleep(2)

            def get_input(prompt: str, options: list[str]) -> str:
                eingabe_2 = input(prompt).lower()   
                if eingabe_2 not in options:
                        print(f"Ungültige Eingabe. Bitte schreibe {', '.join(options[:-1])} oder {options[-1]}.")
                        return get_input(prompt, options)
                return eingabe_2

            if __name__ == "__main__":

                eingabe_1 = get_input(f"Schreibe 'start' und drück Enter um zu Spielen :   ", ["start", "weiter"])
                while True:
                    loss = 0
                    profit = 0
                    money_bet = 0
                    
                    while True:
                        try:
                            money_bet = float(input(f" Du hast {BOLD}{credit_safe:,.2f}{RESET} GKcredits, wie viele möchtest du setzten?   "))
                            if money_bet > credit_safe:
                                print(f" Du hast nicht genug GKcredits. Du hast {BOLD}{credit_safe:,.2f}{RESET} GKcredits")
                            elif money_bet < 0:
                                print(f" Der Einsatz muss grösser als '0' sein")

                            else: 
                                break
                        except ValueError:
                            print(f" Bitte gib eine gültige Zahl ein")

                                
                    credit_safe -= money_bet
                    print("Los gehts!")
                    time.sleep(1) 
                        

                        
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

                    if (first_number == second_number == third_number):
                            
                        if (first_number == second_number == third_number == 7):
                                loss = money_bet * 1000000
                                print(f"Astronomischer Verlust!!! Du hast {BOLD}{loss}{RESET} GKcredits verloren!")
                                
                        elif (first_number + second_number + third_number >= 18):
                                if money_bet >= 5000:
                                    loss = money_bet * 500
                                    print(f"Gigantischer Verlust! Du hast {BOLD}{loss}{RESET} GKcredits verloren! ")
                                    

                                elif money_bet >= 1000:
                                    loss = money_bet * 150
                                    print(f"Riesiger Verlust! Du hast {BOLD}{loss}{RESET} GKcredits verloren!")
                                    

                                elif money_bet >= 500:
                                    loss = money_bet * 100
                                    print(f"Massiver Verlust! Du hast {BOLD}{loss}{RESET} GKcredits verloren!")
                                    

                                elif money_bet >= 0:
                                    loss = money_bet * 50
                                    print(f"Extrem grosser Verlust! Du hast {BOLD}{loss}{RESET} GKcredits verloren!")
                                    

                            
                        elif (first_number + second_number + third_number < 18):
                                if money_bet >= 5000:
                                    loss = money_bet * 15
                                    print(f"Gigantischer Verlust! Du hast {BOLD}{loss}{RESET} GKcredits verloren! ")
                                    
                                elif money_bet >= 1000:
                                    loss = money_bet * 7
                                    print(f"Riesiger Verlust! Du hast {BOLD}{loss}{RESET} GKcredits verloren!")
                                    

                                elif money_bet >= 500:
                                    loss = money_bet * 5
                                    print(f"Massiver Verlust! Du hast {BOLD}{loss}{RESET} GKcredits verloren!")
                                    

                                elif money_bet >= 0:
                                    loss = money_bet * 2
                                    print(f"Extrem grosser Verlust! Du hast {BOLD}{loss}{RESET} GKcredits verloren!")
                                    


                    elif (first_number == second_number) or (first_number == third_number) or (second_number == third_number): 
                            if money_bet >= 5000:
                                    loss = money_bet * 2500
                                    print(f"kleiner Gewinn. Du hast {BOLD}{loss}{RESET} GKcredits gewonnen! ")
                                    

                            elif money_bet >= 1000:
                                    loss = money_bet * 1000
                                    print(f"Sehr kleiner Gewinn. Du hast {BOLD}{loss}{RESET} GKcredits gewonnen!")
                                    

                            elif money_bet >= 500:
                                    profit = money_bet * 500
                                    print(f"Extrem kleiner Gewinn. Du hast {BOLD}{profit}{RESET} GKcredits gewonnen!")
                                    

                            elif money_bet >= 0:
                                    profit = money_bet * 250
                                    print(f"Minimaler Gewinn. Du hast {BOLD}{profit}{RESET} GKcredits gewonnen!")
                                    
                        
                    elif (first_number != second_number) and (first_number != third_number) and (second_number != third_number):
                        if first_number + second_number + third_number >= 16:
                            if money_bet >= 5000:
                                    profit = money_bet * 100000
                                    print(f"Extrem Grosser Gewinn! Du hast {BOLD}{profit}{RESET} GKcredits gewonnen! ")
                                    

                            elif money_bet >= 1000:
                                    profit = money_bet * 50000
                                    print(f"Sehr grosser Gewinn! Du hast {BOLD}{profit}{RESET} GKcredits gewonnen!")
                                    

                            elif money_bet >= 500:
                                    profit = money_bet * 10000
                                    print(f"Mittelgrosser Gewinn!Du hast {BOLD}{profit}{RESET} GKcredits gewonnen!")
                                    

                            elif money_bet >= 0:
                                    profit = money_bet * 5000
                                    print(f"Grosser Gewinn! Du hast {BOLD}{BOLD}{profit}{RESET}{RESET} GKcredits gewonnen!")
                                    
                        elif(first_number + second_number + third_number < 16):
                            profit = money_bet * 1000000000000
                            print(f"Astronomischer Gewinn!!! Du hast {BOLD}{profit}{RESET} gewonnen!")                   
                
                    credit_safe -= loss
                    credit_safe += profit 
                    eingabe_2 = get_input(f"Schreibe 'end' um das Spiel zu beenden, 'weiter' um weiterzuspielen \noder 'points' um deine GKcredits zu sehen: ",["end","points","weiter"])
                    if eingabe_2 == "points":
                            if credit_safe > 0:
                                print (f"Du hast {BOLD}{credit_safe:,.2f}{RESET} GKcredits")
                            elif credit_safe <= 0:
                                print("Du hast keine GKcredits mehr, deswegen wird das Spiel beendet. \nDanke fürs spielen!")
                                break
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