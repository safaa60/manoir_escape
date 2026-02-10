# settings.py
import os

# Fenêtre
WIDTH, HEIGHT = 1000, 600
FPS = 60
TITLE = "Manoir - Escape Horror"

# Couleurs
BLACK = (10, 10, 10)
WHITE = (240, 240, 240)
GRAY = (60, 60, 60)
DARK = (20, 20, 25)
RED = (200, 60, 60)
GREEN = (80, 200, 120)

# Joueur
PLAYER_SPEED = 220  # pixels / seconde
PLAYER_SIZE = (36, 36)

# UI
UI_HEIGHT = 130

# --- ASSETS (chemins absolus, anti FileNotFound) ---
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
ASSETS_DIR = os.path.join(BASE_DIR, "assets")
ASSETS_IMG = os.path.join(ASSETS_DIR, "images")

MENU_BG = os.path.join(ASSETS_IMG, "menu_bg.png")
BTN_FACILE = os.path.join(ASSETS_IMG, "btn_facile.png")
BTN_NORMAL = os.path.join(ASSETS_IMG, "btn_normal.png")
BTN_DIFFICILE = os.path.join(ASSETS_IMG, "btn_difficile.png")
