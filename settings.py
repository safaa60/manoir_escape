import os

WIDTH, HEIGHT = 1000, 600
FPS = 60
TITLE = "Manoir - Escape Horror"

UI_HEIGHT = 130
GAME_H = HEIGHT - UI_HEIGHT

PLAYER_SPEED = 220
PLAYER_SIZE = (36, 36)

WHITE = (240, 240, 240)
GRAY = (60, 60, 60)
DARK = (20, 20, 25)
RED = (200, 60, 60)
GREEN = (80, 200, 120)

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
IMG_DIR = os.path.join(BASE_DIR, "assets", "images")

# ✅ Ton fond est dans assets/images/menu/
MENU_BG = os.path.join(IMG_DIR, "menu", "menu_bg.png")

# ✅ Tes boutons sont à la racine assets/images/
BTN_FACILE = os.path.join(IMG_DIR, "btn_facile.png")
BTN_NORMAL = os.path.join(IMG_DIR, "btn_normal.png")
BTN_DIFFICILE = os.path.join(IMG_DIR, "btn_difficile.png")
