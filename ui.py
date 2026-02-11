# ui.py
import pygame
from settings import WIDTH, HEIGHT, UI_HEIGHT, DARK, GRAY, WHITE
from utils import draw_text

BIG_RULES = [
    "REGLES DU JEU",
    "",
    "But: sortir du manoir avant 10:00",
    "",
    "WASD / Fleches : bouger",
    "E : interagir / ramasser",
    "",
    "Quand l'objectif est fini,",
    "la piece suivante arrive automatiquement."
]

class UI:
    def __init__(self):
        self.msg = ""
        self.msg_t = 0.0

        self.objective = ""
        self.big_rules_t = 10.0   # ✅ 10 secondes en gros au début

    def message(self, text, duration=2.0):
        self.msg = text
        self.msg_t = duration

    def set_objective(self, text):
        self.objective = text

    def update(self, dt):
        if self.msg_t > 0:
            self.msg_t -= dt
            if self.msg_t <= 0:
                self.msg = ""

        if self.big_rules_t > 0:
            self.big_rules_t -= dt

    def draw(self, screen, room_name, inventory, time_left, state):
        # UI barre du bas
        pygame.draw.rect(screen, DARK, (0, HEIGHT - UI_HEIGHT, WIDTH, UI_HEIGHT))
        pygame.draw.line(screen, GRAY, (0, HEIGHT - UI_HEIGHT), (WIDTH, HEIGHT - UI_HEIGHT), 2)

        draw_text(screen, f"Piece: {room_name}", 26, 20, HEIGHT - UI_HEIGHT + 10, WHITE)

        t = max(0, int(time_left))
        mm, ss = t // 60, t % 60
        draw_text(screen, f"Temps: {mm:02d}:{ss:02d}", 26, 820, HEIGHT - UI_HEIGHT + 10, (240, 220, 180))

        # ✅ Afficher UNIQUEMENT ce qu'on doit faire
        if self.objective:
            draw_text(screen, f"Objectif: {self.objective}", 22, 20, HEIGHT - UI_HEIGHT + 42, (230, 230, 230))

        # Inventaire
        draw_text(screen, "Inventaire:", 22, 20, HEIGHT - UI_HEIGHT + 72, WHITE)
        x = 140
        y = HEIGHT - UI_HEIGHT + 70
        for it in inventory[:4]:
            pygame.draw.rect(screen, GRAY, (x, y, 170, 26), border_radius=6)
            draw_text(screen, it, 18, x + 8, y + 5, WHITE)
            x += 180

        # message
        if self.msg:
            draw_text(screen, f"> {self.msg}", 20, 520, HEIGHT - UI_HEIGHT + 72, (220, 80, 80))

        # ✅ règles en GROS au centre pendant 10s
        if self.big_rules_t > 0:
            self.draw_big_rules(screen)

    def draw_big_rules(self, screen):
        overlay = pygame.Surface((WIDTH, HEIGHT - UI_HEIGHT), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 170))
        screen.blit(overlay, (0, 0))

        y = 90
        for i, line in enumerate(BIG_RULES):
            if i == 0:
                draw_text(screen, line, 52, WIDTH // 2, y, (240, 240, 240), center=True)
                y += 70
            else:
                draw_text(screen, line, 30, WIDTH // 2, y, (220, 220, 220), center=True)
                y += 38
