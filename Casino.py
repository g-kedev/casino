#!/usr/bin/env python3

import random
import time
import sys

RESET = '\033[0m' 
FETT = '\033[1m'
UNTERSTRICHEN = '\033[4m'
HINTERGRUND_HELLSCHWARZ = '\033[48;5;235m'
WARNING = '\033[93m'
FAIL = '\033[91m'

DURCHLAUF_STEPS = 10
WECHSEL_SPEED = 0.1
STARTING_MONEY = 10000
STARTING_MONEY_HARDCORE = 100000
STARTING_MONEY_TROLL = 2000
credit_safe = 0
print(f"{FAIL} so sieht fail aus{RESET}")
print("Willkommen, zu meinem Spiel, indem du GKcredits erspielen kannst.")
time.sleep(3)
while True:
    modus_auswahl = input(f"Willst du den Normalen-, den Hardcore-, oder den Trollmodus starten? \n [normal] [hardcore] [troll]   ").lower() 
    if modus_auswahl == "normal":
        while True:
            gewinn= 0
            verlust = 0
            punktestand_laden_abfrage = input("Willst du deinen letzten Punktestand laden? [ja] [nein]   ")
            if punktestand_laden_abfrage == "ja":
                with open("punktestand_normal.txt", "r") as punktestand_abfrage_normal:
                    punktestand_laden_normal = punktestand_abfrage_normal.read().strip()
                    credit_safe = int(punktestand_laden_normal)
                    time.sleep(1)
                    print(f"Punktestand wurde geladen, du hast {credit_safe} GKcredits.")

            elif punktestand_laden_abfrage == "nein":
                time.sleep(1)
                print("Punktestand wurde nicht geladen.")

            else:
                print("Ungültige eingabe.")

            time.sleep(2)        

            print(f"{FETT}{HINTERGRUND_HELLSCHWARZ}Hallo, du befindest dich im normalen Modus, \nverdiene dir GKcredits und werde reich.{RESET}")

            time.sleep(2)

            if credit_safe <= -2000:
                print("Du hast zu grosse Schulden. Das Spiel wird beendet.")
                sys.exit()
            if credit_safe <= 0: 
                credit_safe += STARTING_MONEY
                print(f"Für den Anfang gebe ich dir 10000 GKcredits. Viel Erfolg!{RESET}")
                startgeld_existenz = False

            elif credit_safe > 0:
                print(f"Du hast{FETT}{credit_safe}{RESET} GKcredits. Viel Erfolg!")
                startgeld_existenz = True

            time.sleep(2)

            def get_input(prompt: str, options: list[str]) -> str:
                eingabe_2 = input(prompt).lower()   
                if eingabe_2 not in options:
                        print(f"Ungültige Eingabe. Bitte schreibe {', '.join(options[:-1])} oder {options[-1]} und drücke Enter:   ")
                        return get_input(prompt, options)
                return eingabe_2

            if __name__ == "__main__":

                eingabe_1 = get_input(f"Schreibe 'start' um das Spiel zu beginnen :   ", ["start", "weiter"])
                while True:

                    gewinn = 0
                    geldeinsatz = 0
                    while True:
                        try:
                            geldeinsatz = float(input(f" Du hast {FETT}{credit_safe:,.2f}{RESET} GKcredits, wie viele möchtest du setzten?   "))
                            if geldeinsatz > credit_safe:
                                print(f" Du hast nicht genug GKcredits. Du hast {FETT}{credit_safe:,.2f}{RESET} GKcredits")
                            elif geldeinsatz < 0:
                                print(f" Der Einsatz muss grösser als '0' sein")

                            else: 
                                break
                        except ValueError:
                            print(f" Bitte gib eine gültige Zahl ein")

                                
                    credit_safe -= geldeinsatz
                    print("Los gehts!")
                    time.sleep(1) 
                        

                        
                    for _ in range(DURCHLAUF_STEPS):
                            sys.stdout.write(f"\r{random.randint(1, 9)} {random.randint(1, 9)} {random.randint(1, 9)}")
                            sys.stdout.flush()
                            time.sleep(WECHSEL_SPEED)

                    erste_zahl = random.randint( 1, 9)
                    zweite_zahl = random.randint( 1, 9)
                    dritte_zahl = random.randint( 1, 9)
                    for i in range(3):
                            sys.stdout.write(f"\r{erste_zahl if i >= 0 else ' '} {zweite_zahl if i >= 1 else ' '} {dritte_zahl if i >= 2 else ' '}")
                            sys.stdout.flush()
                            time.sleep(0.5)

                    print(f"\r{erste_zahl} {zweite_zahl} {dritte_zahl}")

                    if (erste_zahl == zweite_zahl == dritte_zahl):
                            
                        if (erste_zahl == zweite_zahl == dritte_zahl == 7):
                                gewinn = geldeinsatz * 1000000
                                print(f"Astronomischer Gewinn!!! Du hast {FETT}{gewinn}{RESET} GKcredits Gewonnen!")
                                
                        elif (erste_zahl + zweite_zahl + dritte_zahl >= 18):
                                if geldeinsatz >= 5000:
                                    gewinn = geldeinsatz * 500
                                    print(f"Gigantischer Gewinn! Du hast {FETT}{gewinn}{RESET} GKcredits gewonnen! ")
                                    

                                elif geldeinsatz >= 1000:
                                    gewinn = geldeinsatz * 150
                                    print(f"Riesiger Gewinn! Du hast {FETT}{gewinn}{RESET} GKcredits gewonnen!")
                                    

                                elif geldeinsatz >= 500:
                                    gewinn = geldeinsatz * 100
                                    print(f"Massiver Gewinn! Du hast {FETT}{gewinn}{RESET} GKcredits gewonnen!")
                                    

                                elif geldeinsatz >= 0:
                                    gewinn = geldeinsatz * 50
                                    print(f"Erstaunlicher Gewinn! Du hast {FETT}{gewinn}{RESET} GKcredits gewonnen!")
                                    

                            
                        elif (erste_zahl + zweite_zahl + dritte_zahl < 18):
                                if geldeinsatz >= 5000:
                                    gewinn = geldeinsatz * 15
                                    print(f"Gigantischer Gewinn! Du hast {FETT}{gewinn}{RESET} GKcredits gewonnen! ")
                                    
                                elif geldeinsatz >= 1000:
                                    gewinn = geldeinsatz * 7
                                    print(f"Riesiger Gewinn! Du hast {FETT}{gewinn}{RESET} GKcredits gewonnen!")
                                    

                                elif geldeinsatz >= 500:
                                    gewinn = geldeinsatz * 5
                                    print(f"Massiver Gewinn! Du hast {FETT}{gewinn}{RESET} GKcredits gewonnen!")
                                    

                                elif geldeinsatz >= 0:
                                    gewinn = geldeinsatz * 2
                                    print(f"Erstaunlicher Gewinn! Du hast {FETT}{gewinn}{RESET} GKcredits gewonnen!")
                                    


                    elif (erste_zahl == zweite_zahl) or (erste_zahl == dritte_zahl) or (zweite_zahl == dritte_zahl): 
                            if geldeinsatz >= 5000:
                                    gewinn = geldeinsatz * 15
                                    print(f"Sehr Grosser Gewinn! Du hast {FETT}{gewinn}{RESET} GKcredits gewonnen! ")
                                    

                            elif geldeinsatz >= 1000:
                                    gewinn = geldeinsatz * 5
                                    print(f"Grosser Gewinn! Du hast {FETT}{gewinn}{RESET} GKcredits gewonnen!")
                                    

                            elif geldeinsatz >= 500:
                                    gewinn = geldeinsatz * 3
                                    print(f"Mittelgrosser Gewinn. Du hast {FETT}{gewinn}{RESET} GKcredits gewonnen!")
                                    

                            elif geldeinsatz >= 0:
                                    gewinn = geldeinsatz * 2
                                    print(f"kleiner Gewinn. Du hast {FETT}{gewinn}{RESET} GKcredits gewonnen!")
                                    
                        
                    elif (erste_zahl != zweite_zahl) and (erste_zahl != dritte_zahl) and (zweite_zahl != dritte_zahl):
                        if erste_zahl + zweite_zahl + dritte_zahl >= 16:
                            if geldeinsatz >= 5000:
                                    gewinn = geldeinsatz * 0.12
                                    print(f"Kleiner Gewinn. Du hast {FETT}{gewinn}{RESET} GKcredits gewonnen! ")
                                    

                            elif geldeinsatz >= 1000:
                                    gewinn = geldeinsatz * 0.12
                                    print(f"Sehr kleiner Gewinn. Du hast {FETT}{gewinn}{RESET} GKcredits gewonnen!")
                                    

                            elif geldeinsatz >= 500:
                                    gewinn = geldeinsatz * 0.12
                                    print(f"Extrem kleiner Gewinn. Du hast {FETT}{gewinn}{RESET} GKcredits gewonnen!")
                                    

                            elif geldeinsatz >= 0:
                                    gewinn = geldeinsatz * 0.12
                                    print(f"Minimaler Gewinn! Du hast {FETT}{FETT}{gewinn}{RESET}{RESET} GKcredits gewonnen!")
                                    
                        elif(erste_zahl + zweite_zahl + dritte_zahl < 18):
                            print("Vielleicht beim nächsten mal")                   
                
                    credit_safe += gewinn 
                    eingabe_2 = get_input(f"Schreibe 'end' um das Spiel zu beenden, 'weiter' um weiterzuspielen \noder 'points' um deine GKcredits zu sehen: ",["end","points","weiter"])
                    if eingabe_2 == "points":
                            if credit_safe > 0:
                                print (f"Du hast {FETT}{credit_safe:,.2f}{RESET} GKcredits")
                            elif credit_safe <= 0:
                                print("Du hast keine GKcredits mehr, deswegen wird das Spiel beendet. Danke fürs spielen!")
                                break
                    elif eingabe_2 == "end":
                            if startgeld_existenz == False:
                                credit_safe -= STARTING_MONEY
                                if credit_safe >= 0:
                                    print(f"Spiel wird beendet. Du hast {FETT}{credit_safe:,.2f}{RESET} GKcredits gewonnen.")

                                elif credit_safe < 0:
                                    print(f"Du hast schulden im Wert von {FETT}{credit_safe:,.2f}{RESET} GKcredits.")
                            elif startgeld_existenz == True:
                                if credit_safe >= 0:
                                    print(f"Spiel wird beendet. Du hast {FETT}{credit_safe:,.2f}{RESET} GKcredits gewonnen.")

                                elif credit_safe < 0:
                                    print(f"Du hast schulden im Wert von {FETT}{credit_safe:,.2f}{RESET} GKcredits.")
                            while True:
                                punktestand_speichern = input ("Willst du deinen Punktestand speichern? [ja] [nein]   ")

                                if punktestand_speichern == "ja" :
                                    if credit_safe >= 0:
                                        file = open("punktestand_normal.txt", "w")
                                        file.write(str(int(credit_safe)))
                                        file.close()
                                        sys.exit()
                                        
                                    elif credit_safe < 0:
                                        absicherung_speichern = input("Du hast schulden, bist du sicher dass du deine GKcredits trotzdem speichern willst? \n[ja] [nein]   ").lower()
                                        if absicherung_speichern == "ja":
                                            print("Der Punktestand wurde gespeichert. Danke fürs spielen!")
                                            file = open("punktestand_normal.txt", "w")
                                            file.write(str(int(credit_safe)))
                                            file.close()
                                            sys.exit()
                                        
                                        
                                        elif absicherung_speichern == "nein":
                                            sys.exit()
                                        
                                        else:
                                            print("Ungültige eingabe.")
                                    

                                elif punktestand_speichern == "nein":
                                        print("Punktestand wurde nicht gespeichert. Danke fürs spielen!")
                                        sys.exit()
                                else:
                                    print("Ungültige eingabe.")
                        
                    elif eingabe_2 == "weiter": 
                        continue






















    elif modus_auswahl == "hardcore":
        while True:
            punktestand_laden_abfrage = input("Willst du deinen letzten Punktestand laden? [ja] [nein]   ")
            if punktestand_laden_abfrage == "ja":
                with open("punktestand_hardcore.txt", "r") as punktestand_abfrage_hardcore:
                    punktestand_laden_hardcore = punktestand_abfrage_hardcore.read().strip()
                    credit_safe = int(punktestand_laden_hardcore)
                    time.sleep(1)
                    print(f"Punktestand wurde geladen, du hast {credit_safe} GKcredits.")

            elif punktestand_laden_abfrage == "nein":
                time.sleep(1)
                print("Punktestand wurde nicht geladen.")

            else:
                print("Ungültige eingabe.")

            time.sleep(2)        

            print(f"{FETT}{HINTERGRUND_HELLSCHWARZ}Willkommen zum {WARNING}hardcore Modus.{RESET}{FETT}{HINTERGRUND_HELLSCHWARZ} Gewinne viel oder verliere alles!{RESET}")

            time.sleep(2)

            if credit_safe <= -2000:
                print("Du hast zu grosse Schulden. Das Spiel wird beendet.")
                sys.exit()
            if credit_safe <= 0: 
                credit_safe += STARTING_MONEY_HARDCORE
                print(f"Für den Anfang gebe ich dir 100000 GKcredits. Versuch nicht Bankrot zu gehen.{RESET}")
                startgeld_existenz = False

            elif credit_safe > 0:
                print(f"Du hast{FETT}{credit_safe}{RESET} GKcredits. Versuch nicht Bankrot zu gehen.")
                startgeld_existenz = True

            time.sleep(2.5)

            def get_input(prompt: str, options: list[str]) -> str:
                eingabe_2 = input(prompt).lower()   
                if eingabe_2 not in options:
                        print(f"Ungültige Eingabe. Bitte schreibe {', '.join(options[:-1])} oder {options[-1]} und drücke Enter:   ")
                        return get_input(prompt, options)
                return eingabe_2

            if __name__ == "__main__":

                eingabe_1 = get_input(f"Schreibe 'start' und drück Enter um zu Spielen :   ", ["start", "weiter"])
                while True:

                    verlust = 0
                    gewinn = 0
                    geldeinsatz = 0
                    while True:
                        try:
                            geldeinsatz = float(input(f" Du hast {FETT}{credit_safe:,.2f}{RESET} GKcredits, wie viele möchtest du setzten?   "))
                            if geldeinsatz > credit_safe:
                                print(f" Du hast nicht genug GKcredits. Du hast {FETT}{credit_safe:,.2f}{RESET} GKcredits")
                            elif geldeinsatz < 0:
                                print(f" Der Einsatz muss grösser als '0' sein")

                            else: 
                                break
                        except ValueError:
                            print(f" Bitte gib eine gültige Zahl ein")

                                
                    credit_safe -= geldeinsatz
                    print("Los gehts!")
                    time.sleep(1) 
                        

                        
                    for _ in range(DURCHLAUF_STEPS):
                            sys.stdout.write(f"\r{random.randint(1, 9)} {random.randint(1, 9)} {random.randint(1, 9)}")
                            sys.stdout.flush()
                            time.sleep(WECHSEL_SPEED)

                    erste_zahl = random.randint( 1, 9)
                    zweite_zahl = random.randint( 1, 9)
                    dritte_zahl = random.randint( 1, 9)
                    
                    for i in range(3):
                            sys.stdout.write(f"\r{erste_zahl if i >= 0 else ' '} {zweite_zahl if i >= 1 else ' '} {dritte_zahl if i >= 2 else ' '}")
                            sys.stdout.flush()
                            time.sleep(0.5)

                    print(f"\r{erste_zahl} {zweite_zahl} {dritte_zahl}")

                    if (erste_zahl == zweite_zahl == dritte_zahl):
                            
                        if (erste_zahl == zweite_zahl == dritte_zahl == 7):
                                gewinn = geldeinsatz * 1000000000000
                                print(f"Astronomischer Gewinn!!! Du hast {FETT}{gewinn}{RESET} GKcredits Gewonnen!")
                                
                        elif (erste_zahl + zweite_zahl + dritte_zahl >= 18):
                                if geldeinsatz >= 500000:
                                    gewinn = geldeinsatz * 1000000
                                    print(f"Gigantischer Gewinn! Du hast {FETT}{gewinn}{RESET} GKcredits gewonnen! ")
                                    

                                elif geldeinsatz >= 100000:
                                    gewinn = geldeinsatz * 500000
                                    print(f"Riesiger Gewinn! Du hast {FETT}{gewinn}{RESET} GKcredits gewonnen!")
                                    

                                elif geldeinsatz >= 20000:
                                    gewinn = geldeinsatz * 50000
                                    print(f"Massiver Gewinn! Du hast {FETT}{gewinn}{RESET} GKcredits gewonnen!")
                                    

                                elif geldeinsatz >= 0:
                                    gewinn = geldeinsatz * 10000
                                    print(f"Erstaunlicher Gewinn! Du hast {FETT}{gewinn}{RESET} GKcredits gewonnen!")
                                    

                            
                        elif (erste_zahl + zweite_zahl + dritte_zahl < 18):
                                if geldeinsatz >= 500000:
                                    gewinn = geldeinsatz * 2500
                                    print(f"Gigantischer Gewinn! Du hast {FETT}{gewinn}{RESET} GKcredits gewonnen! ")
                                    
                                elif geldeinsatz >= 100000:
                                    gewinn = geldeinsatz * 1000
                                    print(f"Riesiger Gewinn! Du hast {FETT}{gewinn}{RESET} GKcredits gewonnen!")
                                    

                                elif geldeinsatz >= 20000:
                                    gewinn = geldeinsatz * 300
                                    print(f"Massiver Gewinn! Du hast {FETT}{gewinn}{RESET} GKcredits gewonnen!")
                                    

                                elif geldeinsatz >= 0:
                                    gewinn = geldeinsatz * 150
                                    print(f"Erstaunlicher Gewinn! Du hast {FETT}{gewinn}{RESET} GKcredits gewonnen!")
                                    


                    elif (erste_zahl == zweite_zahl) or (erste_zahl == dritte_zahl) or (zweite_zahl == dritte_zahl): 
                            if geldeinsatz >= 500000:
                                    gewinn = geldeinsatz * 45
                                    print(f"Sehr Grosser Gewinn! Du hast {FETT}{gewinn}{RESET} GKcredits gewonnen! ")
                                    

                            elif geldeinsatz >= 100000:
                                    gewinn = geldeinsatz * 20
                                    print(f"Grosser Gewinn! Du hast {FETT}{gewinn}{RESET} GKcredits gewonnen!")
                                    

                            elif geldeinsatz >= 20000:
                                    gewinn = geldeinsatz * 10
                                    print(f"Mittelgrosser Gewinn. Du hast {FETT}{gewinn}{RESET} GKcredits gewonnen!")
                                    

                            elif geldeinsatz >= 0:
                                    gewinn = geldeinsatz * 5
                                    print(f"Minimaler Gewinn. Du hast {FETT}{gewinn}{RESET} GKcredits gewonnen!")
                                    
                        
                    elif (erste_zahl != zweite_zahl) and (erste_zahl != dritte_zahl) and (zweite_zahl != dritte_zahl):
                        if erste_zahl + zweite_zahl + dritte_zahl >= 16:
                            if geldeinsatz >= 500000:
                                    verlust = geldeinsatz * 0.1
                                    print(f"Grosser Verlust! Du hast {FETT}{verlust}{RESET} GKcredits verloren.")
                                    

                            elif geldeinsatz >= 100000:
                                    verlust = geldeinsatz * 0.2
                                    print(f"Mittelgrosser Verlust! Du hast {FETT}{verlust}{RESET} GKcredits verloren.")
                                    

                            elif geldeinsatz >= 20000:
                                    verlust = geldeinsatz * 0.3
                                    print(f"Kleiner Verlust. Du hast {FETT}{verlust}{RESET} GKcredits verloren.")
                                    

                            elif geldeinsatz >= 0:
                                    verlust = geldeinsatz * 0.4
                                    print(f"Minimaler Verlust. Du hast {FETT}{FETT}{verlust}{RESET}{RESET} GKcredits verloren.")
                                    
                        elif(erste_zahl + zweite_zahl + dritte_zahl < 18):
                            verlust = geldeinsatz * 1
                            print(f"Maximaler Verlust! Du hast {FETT}{verlust}{RESET} GKcredits verloren.")                   
                
                    credit_safe -= verlust
                    credit_safe += gewinn 
                    eingabe_2 = get_input(f"Schreibe 'end' um das Spiel zu beenden, 'weiter' um weiterzuspielen \noder 'points' um deine GKcredits zu sehen: ",["end","points","weiter"])
                    if eingabe_2 == "points":
                            if credit_safe > 0:
                                print (f"Du hast {FETT}{credit_safe:,.2f}{RESET} GKcredits")
                            elif credit_safe <= 0:
                                print("Du hast keine GKcredits mehr, deswegen wird das Spiel beendet. Danke fürs spielen!")
                                break
                    elif eingabe_2 == "end":
                            if startgeld_existenz == False:
                                credit_safe -= STARTING_MONEY_HARDCORE
                                if credit_safe >= 0:
                                    print(f"Spiel wird beendet. Du hast {FETT}{credit_safe:,.2f}{RESET} GKcredits gewonnen.")

                                elif credit_safe < 0:
                                    print(f"Du hast schulden im Wert von {FETT}{credit_safe:,.2f}{RESET} GKcredits.")
                            elif startgeld_existenz == True:
                                if credit_safe >= 0:
                                    print(f"Spiel wird beendet. Du hast {FETT}{credit_safe:,.2f}{RESET} GKcredits gewonnen.")

                                elif credit_safe < 0:
                                    print(f"Du hast schulden im Wert von {FETT}{credit_safe:,.2f}{RESET} GKcredits.")
                            while True:
                                punktestand_speichern = input ("Willst du deinen Punktestand speichern? [ja] [nein]   ")

                                if punktestand_speichern == "ja" :
                                    if credit_safe >= 0:
                                        file = open("punktestand_hardcore.txt", "w")
                                        file.write(str(int(credit_safe)))
                                        file.close()
                                        sys.exit()
                                        
                                    elif credit_safe < 0:
                                        absicherung_speichern = input("Du hast schulden, bist du sicher dass du deine GKcredits trotzdem speichern willst? \n[ja] [nein]   ").lower()
                                        if absicherung_speichern == "ja":
                                            print("Der Punktestand wurde gespeichert. Danke fürs spielen!")
                                            file = open("punktestand_hardcore.txt", "w")
                                            file.write(str(int(credit_safe)))
                                            file.close()
                                            sys.exit()
                                        
                                        
                                        elif absicherung_speichern == "nein":
                                            sys.exit()
                                        
                                        else:
                                            print("Ungültige eingabe.")
                                    

                                elif punktestand_speichern == "nein":
                                        print("Punktestand wurde nicht gespeichert. Danke fürs spielen!")
                                        sys.exit()
                                else:
                                    print("Ungültige eingabe.")
                        
                    elif eingabe_2 == "weiter": 
                        continue



















    elif modus_auswahl == "troll":
        while True:
            punktestand_laden_abfrage = input("Willst du deinen letzten Punktestand laden? [ja] [nein]   ")
            if punktestand_laden_abfrage == "ja":
                with open("punktestand_troll.txt", "r") as punktestand_abfrage_troll:
                    punktestand_laden_troll = punktestand_abfrage_troll.read().strip()
                    credit_safe = int(punktestand_laden_troll)
                    time.sleep(1)
                    print(f"Punktestand wurde geladen, du hast {credit_safe} GKcredits.")

            elif punktestand_laden_abfrage == "nein":
                time.sleep(1)
                print("Punktestand wurde nicht geladen.")

            else:
                print("Ungültige eingabe.")

            time.sleep(2)        

            print(f"{FETT}{HINTERGRUND_HELLSCHWARZ}Du befindest dich im troll Modus, desto mehr unglück du hast, desto mehr gewinnst du.{RESET}")

            time.sleep(2)

            if credit_safe <= -2000:
                print("Du hast zu grosse Schulden. Das Spiel wird beendet.")
                sys.exit()
            if credit_safe <= 0: 
                credit_safe += STARTING_MONEY_TROLL
                print(f"Für den Anfang gebe ich dir 2000 GKcredits. Viel Erfolg!{RESET}")
                startgeld_existenz = False

            elif credit_safe > 0:
                print(f"Du hast{FETT}{credit_safe}{RESET} GKcredits. Viel Erfolg!")
                startgeld_existenz = True

            time.sleep(2)

            def get_input(prompt: str, options: list[str]) -> str:
                eingabe_2 = input(prompt).lower()   
                if eingabe_2 not in options:
                        print(f"Ungültige Eingabe. Bitte schreibe {', '.join(options[:-1])} oder {options[-1]} und drücke Enter:   ")
                        return get_input(prompt, options)
                return eingabe_2

            if __name__ == "__main__":

                eingabe_1 = get_input(f"Schreibe 'start' und drück Enter um zu Spielen :   ", ["start", "weiter"])
                while True:
                    verlust = 0
                    gewinn = 0
                    geldeinsatz = 0
                    
                    while True:
                        try:
                            geldeinsatz = float(input(f" Du hast {FETT}{credit_safe:,.2f}{RESET} GKcredits, wie viele möchtest du setzten?   "))
                            if geldeinsatz > credit_safe:
                                print(f" Du hast nicht genug GKcredits. Du hast {FETT}{credit_safe:,.2f}{RESET} GKcredits")
                            elif geldeinsatz < 0:
                                print(f" Der Einsatz muss grösser als '0' sein")

                            else: 
                                break
                        except ValueError:
                            print(f" Bitte gib eine gültige Zahl ein")

                                
                    credit_safe -= geldeinsatz
                    print("Los gehts!")
                    time.sleep(1) 
                        

                        
                    for _ in range(DURCHLAUF_STEPS):
                            sys.stdout.write(f"\r{random.randint(1, 9)} {random.randint(1, 9)} {random.randint(1, 9)}")
                            sys.stdout.flush()
                            time.sleep(WECHSEL_SPEED)

                    erste_zahl = random.randint( 1, 9)
                    zweite_zahl = random.randint( 1, 9)
                    dritte_zahl = random.randint( 1, 9)
                    for i in range(3):
                            sys.stdout.write(f"\r{erste_zahl if i >= 0 else ' '} {zweite_zahl if i >= 1 else ' '} {dritte_zahl if i >= 2 else ' '}")
                            sys.stdout.flush()
                            time.sleep(0.5)

                    print(f"\r{erste_zahl} {zweite_zahl} {dritte_zahl}")

                    if (erste_zahl == zweite_zahl == dritte_zahl):
                            
                        if (erste_zahl == zweite_zahl == dritte_zahl == 7):
                                verlust = geldeinsatz * 1000000
                                print(f"Astronomischer Verlust!!! Du hast {FETT}{verlust}{RESET} GKcredits verloren!")
                                
                        elif (erste_zahl + zweite_zahl + dritte_zahl >= 18):
                                if geldeinsatz >= 5000:
                                    verlust = geldeinsatz * 500
                                    print(f"Gigantischer Verlust! Du hast {FETT}{verlust}{RESET} GKcredits verloren! ")
                                    

                                elif geldeinsatz >= 1000:
                                    verlust = geldeinsatz * 150
                                    print(f"Riesiger Verlust! Du hast {FETT}{verlust}{RESET} GKcredits verloren!")
                                    

                                elif geldeinsatz >= 500:
                                    verlust = geldeinsatz * 100
                                    print(f"Massiver Verlust! Du hast {FETT}{verlust}{RESET} GKcredits verloren!")
                                    

                                elif geldeinsatz >= 0:
                                    verlust = geldeinsatz * 50
                                    print(f"Extrem grosser Verlust! Du hast {FETT}{verlust}{RESET} GKcredits verloren!")
                                    

                            
                        elif (erste_zahl + zweite_zahl + dritte_zahl < 18):
                                if geldeinsatz >= 5000:
                                    verlust = geldeinsatz * 15
                                    print(f"Gigantischer Verlust! Du hast {FETT}{verlust}{RESET} GKcredits verloren! ")
                                    
                                elif geldeinsatz >= 1000:
                                    verlust = geldeinsatz * 7
                                    print(f"Riesiger Verlust! Du hast {FETT}{verlust}{RESET} GKcredits verloren!")
                                    

                                elif geldeinsatz >= 500:
                                    verlust = geldeinsatz * 5
                                    print(f"Massiver Verlust! Du hast {FETT}{verlust}{RESET} GKcredits verloren!")
                                    

                                elif geldeinsatz >= 0:
                                    verlust = geldeinsatz * 2
                                    print(f"Extrem grosser Verlust! Du hast {FETT}{verlust}{RESET} GKcredits verloren!")
                                    


                    elif (erste_zahl == zweite_zahl) or (erste_zahl == dritte_zahl) or (zweite_zahl == dritte_zahl): 
                            if geldeinsatz >= 5000:
                                    verlust = geldeinsatz * 2500
                                    print(f"kleiner Gewinn. Du hast {FETT}{verlust}{RESET} GKcredits gewonnen! ")
                                    

                            elif geldeinsatz >= 1000:
                                    verlust = geldeinsatz * 1000
                                    print(f"Sehr kleiner Gewinn. Du hast {FETT}{verlust}{RESET} GKcredits gewonnen!")
                                    

                            elif geldeinsatz >= 500:
                                    gewinn = geldeinsatz * 500
                                    print(f"Extrem kleiner Gewinn. Du hast {FETT}{gewinn}{RESET} GKcredits gewonnen!")
                                    

                            elif geldeinsatz >= 0:
                                    gewinn = geldeinsatz * 250
                                    print(f"Minimaler Gewinn. Du hast {FETT}{gewinn}{RESET} GKcredits gewonnen!")
                                    
                        
                    elif (erste_zahl != zweite_zahl) and (erste_zahl != dritte_zahl) and (zweite_zahl != dritte_zahl):
                        if erste_zahl + zweite_zahl + dritte_zahl >= 16:
                            if geldeinsatz >= 5000:
                                    gewinn = geldeinsatz * 100000
                                    print(f"Extrem Grosser Gewinn! Du hast {FETT}{gewinn}{RESET} GKcredits gewonnen! ")
                                    

                            elif geldeinsatz >= 1000:
                                    gewinn = geldeinsatz * 50000
                                    print(f"Sehr grosser Gewinn! Du hast {FETT}{gewinn}{RESET} GKcredits gewonnen!")
                                    

                            elif geldeinsatz >= 500:
                                    gewinn = geldeinsatz * 10000
                                    print(f"Mittelgrosser Gewinn!Du hast {FETT}{gewinn}{RESET} GKcredits gewonnen!")
                                    

                            elif geldeinsatz >= 0:
                                    gewinn = geldeinsatz * 5000
                                    print(f"Grosser Gewinn! Du hast {FETT}{FETT}{gewinn}{RESET}{RESET} GKcredits gewonnen!")
                                    
                        elif(erste_zahl + zweite_zahl + dritte_zahl < 15):
                            gewinn = geldeinsatz * 1000000000000
                            print(f"Astronomischer Gewinn!!! Du hast {FETT}{gewinn}{RESET} gewonnen!")                   
                
                    credit_safe -= verlust
                    credit_safe += gewinn 
                    eingabe_2 = get_input(f"Schreibe 'end' um das Spiel zu beenden, 'weiter' um weiterzuspielen \noder 'points' um deine GKcredits zu sehen: ",["end","points","weiter"])
                    if eingabe_2 == "points":
                            if credit_safe > 0:
                                print (f"Du hast {FETT}{credit_safe:,.2f}{RESET} GKcredits")
                            elif credit_safe <= 0:
                                print("Du hast keine GKcredits mehr, deswegen wird das Spiel beendet. Danke fürs spielen!")
                                break
                    elif eingabe_2 == "end":
                            if startgeld_existenz == False:
                                credit_safe -= STARTING_MONEY
                                if credit_safe >= 0:
                                    print(f"Spiel wird beendet. Du hast {FETT}{credit_safe:,.2f}{RESET} GKcredits gewonnen.")

                                elif credit_safe < 0:
                                    print(f"Du hast schulden im Wert von {FETT}{credit_safe:,.2f}{RESET} GKcredits.")
                            elif startgeld_existenz == True:
                                if credit_safe >= 0:
                                    print(f"Spiel wird beendet. Du hast {FETT}{credit_safe:,.2f}{RESET} GKcredits gewonnen.")

                                elif credit_safe < 0:
                                    print(f"Du hast schulden im Wert von {FETT}{credit_safe:,.2f}{RESET} GKcredits.")
                            while True:
                                punktestand_speichern = input ("Willst du deinen Punktestand speichern? [ja] [nein]   ")

                                if punktestand_speichern == "ja" :
                                    if credit_safe >= 0:
                                        file = open("punktestand_troll.txt", "w")
                                        file.write(str(int(credit_safe)))
                                        file.close()
                                        sys.exit()
                                        
                                    elif credit_safe < 0:
                                        absicherung_speichern = input("Du hast schulden, bist du sicher dass du deine GKcredits trotzdem speichern willst? \n[ja] [nein]   ").lower()
                                        if absicherung_speichern == "ja":
                                            print("Der Punktestand wurde gespeichert. Danke fürs spielen!")
                                            file = open("punktestand_troll.txt", "w")
                                            file.write(str(int(credit_safe)))
                                            file.close()
                                            sys.exit()
                                        
                                        
                                        elif absicherung_speichern == "nein":
                                            sys.exit()
                                        
                                        else:
                                            print("Ungültige eingabe.")
                                    

                                elif punktestand_speichern == "nein":
                                        print("Punktestand wurde nicht gespeichert. Danke fürs spielen!")
                                        sys.exit()
                                else:
                                    print("Ungültige eingabe.")
                        
                    elif eingabe_2 == "weiter": 
                        continue
    else:
         print("Ungültige Eingabe.")