# data/easy_level.py
import pygame
def R(x,y,w,h): return pygame.Rect(x,y,w,h)

def easy_rooms():
    return {
        "Entrée": {
            "bg": "entree.png",
            "next_room": "Atelier",
            "spawn": (120, 320),
            "walls": [R(0,0,1000,20), R(0,0,20,470), R(980,0,20,470), R(0,450,1000,20)],
            "items": [{"name": "Note", "rect": R(120, 110, 26, 26), "sprite": "note.png"}],
            "objects": [],
            "plates": [],
            "goals": ["pickup:Note"],
        },

        "Atelier": {
            "bg": "atelier.png",
            "next_room": "Cave",
            "spawn": (120, 360),
            "walls": [R(0,0,1000,20), R(0,0,20,470), R(980,0,20,470), R(0,450,1000,20)],
            "items": [],
            "objects": [
                {"id": "crate1", "rect": R(260, 280, 40, 40), "sprite": "crate.png"},
                {"id": "crate2", "rect": R(620, 280, 40, 40), "sprite": "crate.png"},
            ],
            "plates": [
                {"id": "plate1", "rect": R(280, 380, 50, 50), "sprite": "plate.png"},
                {"id": "plate2", "rect": R(640, 380, 50, 50), "sprite": "plate.png"},
            ],
            "goals": ["plates:2"],
        },

        "Cave": {
            "bg": "cave.png",
            "next_room": "Sortie",
            "spawn": (120, 320),
            "walls": [R(0,0,1000,20), R(0,0,20,470), R(980,0,20,470), R(0,450,1000,20)],
            "items": [{"name": "Clé de sortie", "rect": R(820, 380, 26, 26), "sprite": "key_exit.png"}],
            "objects": [],
            "plates": [],
            "goals": ["pickup:Clé de sortie"],
        },

        "Sortie": {
            "bg": "sortie.png",
            "next_room": None,
            "spawn": (120, 320),
            "walls": [R(0,0,1000,20), R(0,0,20,470), R(980,0,20,470), R(0,450,1000,20)],
            "items": [],
            "objects": [],
            "plates": [],
            # ✅ pas de victoire auto : il faut utiliser la clé sur la porte
            "goals": [],
            "door": {
               "rect": R(410, 90, 180, 260), # zone porte (adapte si besoin)
                "needs_item": "Clé de sortie"
            }
        },
    }
