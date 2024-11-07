from config.config import *
import time

items_bought = []

class Item:
        consumable = False
        def __init__(self, name, price, skill_description):
                self.item_name = name
                self.item_price = price
                self.item_skill = skill_description
        def __str__(self):
                return f"{self.item_name}, {self.item_skill} [{self.item_price}]"
        def manipulate_profit(self, profit):
                return profit

class GoldenStatueItem(Item):
        def manipulate_profit(self, profit):
                return profit * 2.5 if profit >= 0 else profit

#not in use yet
class ThreeTimesMultiplierItem(Item):
        consumable = False
        counter = 3
        def manipulate_profit(self, profit, three_times_multiplier_status):
                if three_times_multiplier_status == "active":
                        if counter >= 1:
                                counter -= 1
                                if counter == 0:
                                        consumable = True
                return profit * 3 if profit >= 0 else profit


def casino_shop (credit_safe):
        print(f"{BOLD}Willkomen im Casino Shop kaufe Souvenirs, um von Boni zu profitieren.{RESET}")
        while True:
                items = [
                Item("Kleeblatt",200000, "Erhöht das Glück des Spielers moderat"),
                GoldenStatueItem("Goldene Statue", 1000000, "+150% auf jeden Gewinn."),
                Item("VIP-Mitgliedschaft", 200000, "Gewährt exklusiven Zugang zu einer Auswahl an besonderen Spielen, die nur für VIP-Mitglieder verfügbar sind."),
                Item("Starker mystischer Anhänger", 125000, "Der Anhänger kann zufällig entweder einen positiven oder negativen starken Effekt auf den Träger ausüben."),
                Item("Schwacher mystischer Anhänger", 50000, "Der Anhänger kann zufällig entweder einen positiven oder negativen schwachen Effekt auf den Träger ausüben."),
                Item("3-facher Geld multiplikator", 150000, "Verdreifacht den Gewinn."),
                ]
                time.sleep(0)
                print("Hier ist das Momentane Angebot:")
                for item in items:
                        print(item)
                print(f"Du hast {BOLD}{credit_safe}{RESET} GKcredits.")
                offer = input("Willst du etwas kaufen oder den Shop verlassen? [item] [leave]   ").lower()
                selected_item = None
                for item in items:
                        if offer == item.item_name.lower():
                                selected_item = item
                                break
                if offer == "leave": 
                        break
                elif selected_item != None:
                        if selected_item.item_name in items_bought:
                                print(f"{BOLD}{BACKGROUNDCOLOR_LIGHTBLACK}{selected_item.item_name}{RESET} wurde schon gekauft.") 
                        else:
                                if credit_safe > selected_item.item_price:
                                        credit_safe -= selected_item.item_price 
                                        items_normal.append(selected_item)
                                        items_bought.append(selected_item.item_name)
                                        if selected_item.item_name == "3-facher geld multiplikator" or "3 facher geld multiplikator":
                                                three_time_multiplicator_uses = 3
                                        print(f"{BOLD}{BACKGROUNDCOLOR_LIGHTBLACK}{selected_item.item_name}{RESET} wurde erfolgreich gekauft.")
                                else:
                                        money_item_diff = selected_item.item_price - credit_safe
                                        print(f"Du hast nicht genug Geld dir fehlen {BOLD}{BACKGROUNDCOLOR_LIGHTBLACK}{money_item_diff}{RESET} GKcredits.")
                else:
                        print(f"{BOLD}Ungültiges Item.{RESET}")
                time.sleep(2.5)
        return credit_safe, items_normal, items_bought
