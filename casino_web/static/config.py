RESET = "\033[0m"
BOLD = "\033[1m"
UNDERLINE = "\033[4m"
BACKGROUNDCOLOR_LIGHTBLACK = "\033[48;5;235m"
WARNING = "\033[93m"
FAIL = "\033[91m"
USERNAME_MAX_LENGTH = 150
SAVESTATE_NAME_MAX_LENGTH = 300

CONFIG = {
    "SPINNING_STEPS": 10,
    "CHANGING_SPEED": 0.1,
    "normal": {
        "items": [],
        "items_bought": [],
        "STARTING_MONEY": 25000,
        "mode_welcome_message": f"{BOLD}{BACKGROUNDCOLOR_LIGHTBLACK}Hallo, du befindest dich im normalen Modus, verdiene dir GKcredits und werde reich.{RESET}",
        "jackpot": [{"threshold": 0, "profit": 1000000000000000000}],
        "triple": [
            {"threshold": 5000, "profit": 500},
            {"threshold": 1000, "profit": 150},
            {"threshold": 500, "profit": 100},
            {"threshold": 0, "profit": 50},
        ],
        "double": [
            {"threshold": 5000, "profit": 15},
            {"threshold": 1000, "profit": 7},
            {"threshold": 500, "profit": 5},
            {"threshold": 0, "profit": 2},
        ],
        "single": [
            {"threshold": 1000000, "profit": 0.01},
            {"threshold": 10000, "profit": 0.05},
            {"threshold": 100, "profit": 0.5},
            {"threshold": 0, "profit": 0.05},
        ],
    },
    "hardcore": {
        "items": [],
        "items_bought": [],
        "STARTING_MONEY": 300000,
        "mode_welcome_message": f"{BOLD}{BACKGROUNDCOLOR_LIGHTBLACK}Willkommen zum {FAIL}hardcore Modus.{RESET}{BOLD}{BACKGROUNDCOLOR_LIGHTBLACK} Gewinne viel oder verliere alles!{RESET}",
        "jackpot": [{"threshold": 0, "profit": 1000000000000000000}],
        "triple": [
            {"threshold": 500000, "profit": 1000000},
            {"threshold": 100000, "profit": 500000},
            {"threshold": 20000, "profit": 50000},
            {"threshold": 0, "profit": 10000},
        ],
        "double": [
            {"threshold": 500000, "profit": 45},
            {"threshold": 100000, "profit": 20},
            {"threshold": 20000, "profit": 10},
            {"threshold": 0, "profit": 5},
        ],
        "single": [
            {"threshold": 500000, "profit": -0.45},
            {"threshold": 100000, "profit": -0.65},
            {"threshold": 20000, "profit": -0.75},
            {"threshold": 0, "profit": -0.85},
            # negativ win it takes the "profit" from the credit safe addtionaly to the money bet to create an even bigger loss
        ],
    },
    "troll": {
        "items": [],
        "items_bought": [],
        "STARTING_MONEY": 2000,
        "mode_welcome_message": f"{BOLD}{BACKGROUNDCOLOR_LIGHTBLACK}Du befindest dich im troll Modus, desto weniger glück du hast, \ndesto mehr gewinnst du.{RESET}",
        "jackpot_negativ": [
            {"threshold": 0, "profit": -1000000000000000}
            # negativ win it takes the "profit" from the credit safe addtionaly to the money bet to create an even bigger loss
        ],
        "triple": [
            {"threshold": 5000, "profit": -50},
            {"threshold": 1000, "profit": -15},
            {"threshold": 500, "profit": -10},
            {"threshold": 0, "profit": -5},
            # negativ win it takes the "profit" from the credit safe addtionaly to the money bet to create an even bigger loss
        ],
        "double": [
            {"threshold": 5000, "profit": -25},
            {"threshold": 1000, "profit": -10},
            {"threshold": 500, "profit": -5},
            {"threshold": 0, "profit": -2},
            # at the biggest money bet it takes the "profit" from the credit safe addtionaly to the money bet to create an even bigger loss
        ],
        "jackpot_reversed": [{"threshold": 0, "profit": 1000000000000000000}],
        "single": [
            {"threshold": 5000, "profit": 10000},
            {"threshold": 1000, "profit": 5000},
            {"threshold": 500, "profit": 1000},
            {"threshold": 0, "profit": 500},
        ],
    },
}

PROFIT_OUTPUT = {
    "profit": [
        {"threshold": 1000000000, "expression": "Astronomical"},
        {"threshold": 100000000, "expression": "Gigantic"},
        {"threshold": 10000000, "expression": "Unbelievable"},
        {"threshold": 1000000, "expression": "Legendary"},
        {"threshold": 500000, "expression": "Grand"},
        {"threshold": 250000, "expression": "Extremly large"},
        {"threshold": 100000, "expression": "Very Large"},
        {"threshold": 50000, "expression": "Large"},
        {"threshold": 10000, "expression": "Medium"},
        {"threshold": 5000, "expression": "Small"},
        {"threshold": 1000, "expression": "Very Small"},
        {"threshold": 100, "expression": "Extremely Small"},
        {"threshold": 0, "expression": "Minimal"},
    ],
    "loss": [
        {"threshold": 0, "expression": "Minimal"},
        {"threshold": -100, "expression": "Extremly Small"},
        {"threshold": -1000, "expression": "Very Small"},
        {"threshold": -5000, "expression": "Small"},
        {"threshold": -10000, "expression": "Medium"},
        {"threshold": -50000, "expression": "Large"},
        {"threshold": -100000, "expression": "Very Large"},
        {"threshold": -250000, "expression": "Extremly Large"},
        {"threshold": -500000, "expression": "Grand"},
        {"threshold": -1000000, "expression": "Legendary"},
        {"threshold": -10000000, "expression": "Unbelievable"},
        {"threshold": -100000000, "expression": "Gigantic"},
        {"threshold": -1000000000, "expression": "Astronomical"},
    ],
}
