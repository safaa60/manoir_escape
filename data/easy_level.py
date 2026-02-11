# data/easy_level.py
import pygame
def R(x,y,w,h): return pygame.Rect(x,y,w,h)

def easy_rooms():
    return {
        "Entrée": {
            "bg": "entree.png",
            "next_room": "Atelier",
            "walls": [R(0,0,1000,20), R(0,0,20,470), R(980,0,20,470), R(0,450,1000,20)],
            "items": [
                {"name": "Note", "rect": R(100, 110, 26, 26), "sprite": "note.png", "picked": False},
            ],
            "objects": [],
            "plates": [],
            "goals": ["pickup:Note"],  # objectif: ramasser la note
        },

        "Atelier": {
            "bg": "atelier.png",
            "next_room": "Cave",
            "walls": [R(0,0,1000,20), R(0,0,20,470), R(980,0,20,470), R(0,450,1000,20)],
            "items": [],
            "objects": [
                {"id": "crate1", "rect": R(260, 190, 40, 40), "sprite": "crate.png"},
                {"id": "crate2", "rect": R(680, 190, 40, 40), "sprite": "crate.png"},
            ],
            "plates": [
                {"id": "plate1", "rect": R(300, 360, 50, 50), "sprite": "plate.png"},
                {"id": "plate2", "rect": R(650, 360, 50, 50), "sprite": "plate.png"},
            ],
            "goals": ["plates:2"],  # objectif: 2 caisses sur 2 plaques
        },

        "Cave": {
            "bg": "cave.png",
            "next_room": "Sortie",
            "walls": [R(0,0,1000,20), R(0,0,20,470), R(980,0,20,470), R(0,450,1000,20)],
            "items": [
                {"name": "Clé de sortie", "rect": R(820, 380, 26, 26), "sprite": "key_exit.png", "picked": False},
            ],
            "objects": [],
            "plates": [],
            "goals": ["pickup:Clé de sortie"],  # objectif: récupérer la clé
        },

        "Sortie": {
            "bg": "sortie.png",
            "next_room": None,
            "walls": [R(0,0,1000,20), R(0,0,20,470), R(980,0,20,470), R(0,450,1000,20)],
            "items": [],
            "objects": [],
            "plates": [],
            "goals": [],  # rien
        },
    }
