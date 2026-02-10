# ui.py
import pygame
from settings import UI_HEIGHT, WIDTH, HEIGHT, DARK, GRAY, WHITE

from utils import draw_text

class UI:
    def __init__(self):
        self.message = ""
        self.message_timer = 0.0
        self.fear = 0

    def push_message(self, text, duration=2.5, fear_gain=0):
        self.message = text
        self.message_timer = duration
        self.fear = min(100, self.fear + fear_gain)

    def update(self, dt):
        if self.message_timer > 0:
            self.message_timer -= dt
            if self.message_timer <= 0:
                self.message = ""

    def draw(self, screen, inventory, room_name):
        ui_rect = pygame.Rect(0, HEIGHT - UI_HEIGHT, WIDTH, UI_HEIGHT)
        pygame.draw.rect(screen, DARK, ui_rect)
        pygame.draw.line(screen, GRAY, (0, HEIGHT - UI_HEIGHT), (WIDTH, HEIGHT - UI_HEIGHT), 2)

        draw_text(screen, f"Pièce : {room_name}", 28, 20, HEIGHT - UI_HEIGHT + 12, WHITE)

        draw_text(screen, f"Peur: {self.fear}/100", 24, 20, HEIGHT - UI_HEIGHT + 45, (200, 120, 120))
        bar_x, bar_y = 120, HEIGHT - UI_HEIGHT + 48
        pygame.draw.rect(screen, GRAY, (bar_x, bar_y, 200, 18))
        pygame.draw.rect(screen, (180, 80, 80), (bar_x, bar_y, 2 * self.fear, 18))

        draw_text(screen, "Inventaire:", 24, 360, HEIGHT - UI_HEIGHT + 12, WHITE)
        x = 360
        y = HEIGHT - UI_HEIGHT + 44
        for it in inventory.items:
            pygame.draw.rect(screen, GRAY, (x, y, 160, 28), border_radius=6)
            draw_text(screen, it, 22, x + 8, y + 5, WHITE)
            y += 36

        if self.message:
            draw_text(screen, f"> {self.message}", 26, 20, HEIGHT - UI_HEIGHT + 88, (220, 80, 80))
