import random
import time
import sys

reset = '\033[0m' 
fett = '\033[1m'
unterstrichen = '\033[4m'
hintergrund_hellschwarz = '\033[48;5;235m'
credit_safe = 500

print(f"{fett}{hintergrund_hellschwarz}Willkommen zu meinem Spiel bei dem du GKcredits gewinnen kannst, für den Anfang gebe ich dir 500 GKcredits. Viel Erfolg!{reset}")

while True:

    gewinn = 0
    geldeinsatz = 0

    eingabe_1 = input(f" Schreibe 'start' und drück Enter um zu Spielen :   ").lower()
    if eingabe_1 in ["start","weiter"]:
        while True:
            try:
                geldeinsatz = int(input(f" Du hast {credit_safe} GKcredits, wie viele möchtest du setzten?   "))
                if geldeinsatz > credit_safe:
                    print(f" Du hast nicht genug GKcredits. Du hast {credit_safe} GKcredits")
                elif geldeinsatz < 0:
                      print(f" Der Einsatz muss grösser als '0' sein")

                else: 
                      break
            except ValueError:
                  print(f" Bitte gib eine gültige Zahl ein")
    else: 
        print(f" Ungültige Eingabe. Bitte schreibe 'start', um zu spielen.")
        
                
    credit_safe -= geldeinsatz
    print("Los gehts!")
    time.sleep(1) 
        

    durchlauf_steps = 10
    wechsel_speed = 0.1
        
    for _ in range(durchlauf_steps):
            sys.stdout.write(f"\r{random.randint(1, 9)} {random.randint(1, 9)} {random.randint(1, 9)}")
            sys.stdout.flush()
            time.sleep(wechsel_speed)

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
                gewinn = geldeinsatz * 10000
                print(f"Astronomischer Gewinn!!! Du hast {gewinn} GKcredits Gewonnen!")
                credit_safe += gewinn
            
        elif (erste_zahl + zweite_zahl + dritte_zahl >= 18):
                if geldeinsatz >= 5000:
                    gewinn = geldeinsatz * 50
                    print(f"Gigantischer Gewinn! Du hast {gewinn} GKcredits gewonnen! ")
                    credit_safe += gewinn

                elif geldeinsatz >= 1000:
                    gewinn = geldeinsatz * 15
                    print(f"Riesiger Gewinn! Du hast {gewinn} GKcredits gewonnen!")
                    credit_safe += gewinn

                elif geldeinsatz >= 500:
                    gewinn = geldeinsatz * 10
                    print(f"Massiver Gewinn! Du hast {gewinn} GKcredits gewonnen!")
                    credit_safe += gewinn

                elif geldeinsatz >= 0:
                    gewinn = geldeinsatz * 5
                    print(f"Erstaunlicher Gewinn! Du hast {gewinn} GKcredits gewonnen!")
                    credit_safe += gewinn

            
        elif (erste_zahl + zweite_zahl + dritte_zahl < 18):
                if geldeinsatz >= 5000:
                    gewinn = geldeinsatz * 5
                    print(f"Gigantischer Gewinn! Du hast {gewinn} GKcredits gewonnen! ")
                    credit_safe += gewinn
                elif geldeinsatz >= 1000:
                    gewinn = geldeinsatz * 3
                    print(f"Riesiger Gewinn! Du hast {gewinn} GKcredits gewonnen!")
                    credit_safe += gewinn

                elif geldeinsatz >= 500:
                    gewinn = geldeinsatz * 2
                    print(f"Massiver Gewinn! Du hast {gewinn} GKcredits gewonnen!")
                    credit_safe += gewinn

                elif geldeinsatz >= 0:
                    gewinn = geldeinsatz * 1.5
                    print(f"Erstaunlicher Gewinn! Du hast {gewinn} GKcredits gewonnen!")
                    credit_safe += gewinn


    elif (erste_zahl == zweite_zahl) or (erste_zahl == dritte_zahl) or (zweite_zahl == dritte_zahl): 
            if geldeinsatz >= 5000:
                    gewinn = geldeinsatz * 3
                    print(f"Sehr Grosser Gewinn! Du hast {gewinn} GKcredits gewonnen! ")
                    credit_safe += gewinn

            elif geldeinsatz >= 1000:
                    gewinn = geldeinsatz * 2
                    print(f"Grosser Gewinn! Du hast {gewinn} GKcredits gewonnen!")
                    credit_safe += gewinn

            elif geldeinsatz >= 500:
                    gewinn = geldeinsatz * 1.5
                    print(f"Mittelgrosser Gewinn. Du hast {gewinn} GKcredits gewonnen!")
                    credit_safe += gewinn

            elif geldeinsatz >= 0:
                    gewinn = geldeinsatz * 1.2
                    print(f"kleiner Gewinn. Du hast {gewinn} GKcredits gewonnen!")
                    credit_safe += gewinn
        
    elif (erste_zahl != zweite_zahl) and (erste_zahl != dritte_zahl) and (zweite_zahl != dritte_zahl):
        if erste_zahl + zweite_zahl + dritte_zahl >= 16:
            if geldeinsatz >= 5000:
                    gewinn = geldeinsatz * 0.12
                    print(f"Kleiner Gewinn. Du hast {gewinn} GKcredits gewonnen! ")
                    credit_safe += gewinn

            elif geldeinsatz >= 1000:
                    gewinn = geldeinsatz * 0.12
                    print(f"Sehr kleiner Gewinn. Du hast {gewinn} GKcredits gewonnen!")
                    credit_safe += gewinn

            elif geldeinsatz >= 500:
                    gewinn = geldeinsatz * 0.12
                    print(f"Extrem kleiner Gewinn. Du hast {gewinn} GKcredits gewonnen!")
                    credit_safe += gewinn

            elif geldeinsatz >= 0:
                    gewinn = geldeinsatz * 0.12
                    print(f"Minimaler Gewinn! Du hast {gewinn} GKcredits gewonnen!")
                    credit_safe += gewinn
        elif(erste_zahl + zweite_zahl + dritte_zahl < 18):
              print("Vielleicht beim nächsten mal")                   

    while True:   
        eingabe_2 = input(f"Schreibe 'end' um das Spiel zu beenden, 'weiter' um weiterzuspielen oder 'points' um deine GKcredits zu sehen:   ").lower()   
        if eingabe_2 == "points":
                print (f"Du hast {credit_safe} GKcredits")
                

        elif eingabe_2 == "end":
                credit_safe -= 501
                if credit_safe > 0:
                    print(f"Spiel wird beendet. Du hast {credit_safe} GKcredits gewonnen.")
                elif credit_safe <= 0:
                    print(f"du hast {credit_safe} GKcredits")
                    break

        elif eingabe_2 == "weiter": 
            continue
        
        else:
            print("Ungültige Eingabe. Bitte schreibe 'start', 'weiter', 'end' oder 'points' und drücke Enter:   ").lower()

    
        



