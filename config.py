RESET = '\033[0m' 
BOLD = '\033[1m'
UNDERLINE = '\033[4m'
BACKGROUNDCOLOR_LIGHTBLACK = '\033[48;5;235m'
WARNING = '\033[93m'
FAIL = '\033[91m'

CONFIG = {   
    "SPINNING_STEPS": 10,
    "CHANGING_SPEED": 0.1,
    "normal": {
        "items" : [],
        "STARTING_MONEY": 10000,
        "mode_welcome_message": f"{BOLD}{BACKGROUNDCOLOR_LIGHTBLACK}Hallo, du befindest dich im normalen Modus, verdiene dir GKcredits und werde reich.{RESET}",
        "savefile": "punktestand_normal.txt", 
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
        "items": [],
        "STARTING_MONEY": 100000,
        "mode_welcome_message": f"{BOLD}{BACKGROUNDCOLOR_LIGHTBLACK}Willkommen zum {FAIL}hardcore Modus.{RESET}{BOLD}{BACKGROUNDCOLOR_LIGHTBLACK} Gewinne viel oder verliere alles!{RESET}",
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
        "items": [], 
        "STARTING_MONEY": 2000,
        "mode_welcome_message": f"{BOLD}{BACKGROUNDCOLOR_LIGHTBLACK}Du befindest dich im troll Modus, desto weniger glück du hast, \ndesto mehr gewinnst du.{RESET}",
        "savefile": "punktestand_troll.txt", 
         "jackpot_negativ": [
              {"threshold" : 0, "profit": -1000000000000000}
              #negativ win it takes the "profit" from the credit safe addtionaly to the money bet to create an even bigger loss
         ],
       "triple": [
            { "threshold": 5000,"profit": -50 },
            { "threshold": 1000,"profit": -15 },
            { "threshold": 500, "profit": -10 },
            { "threshold": 0,   "profit": -5 },
            #negativ win it takes the "profit" from the credit safe addtionaly to the money bet to create an even bigger loss
        ],
        "double": [
            { "threshold": 5000, "profit": -25 },
            { "threshold": 1000, "profit": -10 },
            { "threshold": 500,  "profit": -5 },
            { "threshold": 0,    "profit": -2 },
            #at the biggest money bet it takes the "profit" from the credit safe addtionaly to the money bet to create an even bigger loss
        ],
        "jackpot_reversed": [
             {"threshold": 0, "profit": 1000000000000000000}
        ],
        "single" : [
            { "threshold": 5000, "profit": 10000 },
            { "threshold": 1000, "profit": 5000 },
            { "threshold": 500,  "profit": 1000 },
            { "threshold": 0,    "profit": 500 },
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