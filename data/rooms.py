# data/rooms.py
import pygame

def R(x, y, w, h):
    return pygame.Rect(x, y, w, h)

ROOMS = {
    "Entrée": {
        "bg_color": (18, 18, 22),
        "walls": [
            R(0, 0, 1000, 20), R(0, 0, 20, 470), R(980, 0, 20, 470),
            R(0, 450, 1000, 20),
            R(260, 110, 20, 200),  # pilier
        ],
        "items": [
            {"name": "Note froissée", "rect": R(120, 120, 26, 26)},
        ],
        "exits": [
            {"to": "Couloir", "rect": R(930, 200, 50, 90), "locked": False},
        ],
        "locks": {}
    },

    "Couloir": {
        "bg_color": (14, 14, 18),
        "walls": [
            R(0, 0, 1000, 20), R(0, 0, 20, 470), R(980, 0, 20, 470),
            R(0, 450, 1000, 20),
            R(420, 80, 160, 20),  # obstacle
        ],
        "items": [
            {"name": "Bougie", "rect": R(520, 360, 26, 26)},
        ],
        "exits": [
            {"to": "Entrée", "rect": R(0, 200, 40, 90), "locked": False},
            {"to": "Cuisine", "rect": R(400, 20, 120, 30), "locked": False},
            {"to": "Bibliothèque", "rect": R(930, 80, 50, 90), "locked": True, "lock_id": "cle_biblio"},
            {"to": "Sous-sol", "rect": R(930, 300, 50, 90), "locked": True, "lock_id": "code_soussol"},
        ],
        "locks": {
            "cle_biblio": {"type": "key", "required_item": "Clé rouillée", "fail_msg": "La porte est verrouillée. Il faut une clé."},
            "code_soussol": {"type": "code", "puzzle_id": "porte_code_bibliotheque", "fail_msg": "Un clavier grésille... Il faut un code."},
        }
    },

    "Cuisine": {
        "bg_color": (20, 16, 14),
        "walls": [
            R(0, 0, 1000, 20), R(0, 0, 20, 470), R(980, 0, 20, 470),
            R(0, 450, 1000, 20),
            R(300, 200, 400, 20),
        ],
        "items": [
            {"name": "Clé rouillée", "rect": R(820, 120, 26, 26)},
        ],
        "exits": [
            {"to": "Couloir", "rect": R(440, 440, 120, 20), "locked": False},
        ],
        "locks": {}
    },

    "Bibliothèque": {
        "bg_color": (12, 10, 14),
        "walls": [
            R(0, 0, 1000, 20), R(0, 0, 20, 470), R(980, 0, 20, 470),
            R(0, 450, 1000, 20),
            R(200, 70, 600, 20),
            R(200, 70, 20, 260),
            R(780, 70, 20, 260),
        ],
        "items": [],
        "exits": [
            {"to": "Couloir", "rect": R(0, 200, 40, 90), "locked": False},
        ],
        "locks": {}
    },

    "Sous-sol": {
        "bg_color": (8, 8, 10),
        "walls": [
            R(0, 0, 1000, 20), R(0, 0, 20, 470), R(980, 0, 20, 470),
            R(0, 450, 1000, 20),
            R(480, 20, 20, 220),
        ],
        "items": [],
        "exits": [
            {"to": "Couloir", "rect": R(0, 200, 40, 90), "locked": False},
        ],
        "locks": {}
    },
}
