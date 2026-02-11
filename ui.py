# ui.py
import pygame
from settings import WIDTH, HEIGHT, UI_HEIGHT, DARK, GRAY, WHITE
from utils import draw_text

class UI:
    def __init__(self):
        self.msg = ""
        self.msg_t = 0.0
        self.objective = ""
        self.rules_timer = 10.0  # afficher règles 10s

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
        if self.rules_timer > 0:
            self.rules_timer -= dt

    def draw(self, screen, room, inventory, time_left, state, final_time_used=None):
        # HUD bas
        pygame.draw.rect(screen, DARK, (0, HEIGHT - UI_HEIGHT, WIDTH, UI_HEIGHT))
        pygame.draw.line(screen, GRAY, (0, HEIGHT - UI_HEIGHT), (WIDTH, HEIGHT - UI_HEIGHT), 2)

        draw_text(screen, f"Piece: {room}", 26, 20, HEIGHT - UI_HEIGHT + 10, WHITE)

        t = max(0, int(time_left))
        mm, ss = t // 60, t % 60
        draw_text(screen, f"Temps: {mm:02d}:{ss:02d}", 26, WIDTH - 200, HEIGHT - UI_HEIGHT + 10, (240, 220, 180))

        if self.objective:
            draw_text(screen, f"Objectif: {self.objective}", 22, 20, HEIGHT - UI_HEIGHT + 42, WHITE)

        # Inventaire
        draw_text(screen, "Inventaire:", 22, 20, HEIGHT - UI_HEIGHT + 72, WHITE)
        x = 140
        for it in inventory:
            pygame.draw.rect(screen, GRAY, (x, HEIGHT - UI_HEIGHT + 70, 180, 26), border_radius=6)
            draw_text(screen, it, 18, x + 8, HEIGHT - UI_HEIGHT + 75, WHITE)
            x += 190

        # Message bas
        if self.msg:
            draw_text(screen, self.msg, 18, 520, HEIGHT - UI_HEIGHT + 92, (220, 80, 80))

        # Règles (10 secondes au début)
        if self.rules_timer > 0 and state == "PLAY":
            self.draw_rules(screen)

        if state == "WIN":
            self.draw_end(screen, True, final_time_used)
        elif state == "GAME_OVER":
            self.draw_end(screen, False, final_time_used)

    def draw_rules(self, screen):
        overlay = pygame.Surface((WIDTH, HEIGHT - UI_HEIGHT), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 180))
        screen.blit(overlay, (0, 0))

        lines = [
            "REGLES DU JEU",
            "",
            "But : sortir du manoir avant la fin du temps",
            "",
            "Deplacement : WASD / Fleches",
            "Interaction : E",
            "",
            "Les pieces s'enchainent automatiquement",
            "quand les enigmes sont resolues."
        ]

        y = 100
        for i, line in enumerate(lines):
            size = 48 if i == 0 else 28
            draw_text(screen, line, size, WIDTH // 2, y, WHITE, center=True)
            y += 45

    def draw_end(self, screen, win, final_time_used):
        overlay = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 210))
        screen.blit(overlay, (0, 0))

        title = "VICTOIRE !" if win else "GAME OVER"
        color = (80, 220, 140) if win else (220, 80, 80)

        draw_text(screen, title, 70, WIDTH // 2, 140, color, center=True)

        msg = (
            "Super ! Tu t'es echappe de ce manoir maudit..."
            if win else
            "Le manoir t'a englouti..."
        )
        draw_text(screen, msg, 32, WIDTH // 2, 230, WHITE, center=True)

        if final_time_used is not None:
            mm = int(final_time_used) // 60
            ss = int(final_time_used) % 60
            draw_text(screen, f"Temps: {mm:02d}:{ss:02d}", 34, WIDTH // 2, 300, WHITE, center=True)

        draw_text(screen, "ENTREE : retour au menu", 30, WIDTH // 2, 380, WHITE, center=True)
