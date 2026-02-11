import os
import pygame
from settings import WIDTH, HEIGHT, MENU_BG, BTN_FACILE, BTN_NORMAL, BTN_DIFFICILE
from utils import draw_text
import os
print("MENU_BG:", MENU_BG, os.path.exists(MENU_BG))
print("BTN_FACILE:", BTN_FACILE, os.path.exists(BTN_FACILE))
print("BTN_NORMAL:", BTN_NORMAL, os.path.exists(BTN_NORMAL))
print("BTN_DIFFICILE:", BTN_DIFFICILE, os.path.exists(BTN_DIFFICILE))


def load_image(path, size=None, alpha=True):
    if not os.path.exists(path):
        return None
    img = pygame.image.load(path)
    img = img.convert_alpha() if alpha else img.convert()
    if size:
        img = pygame.transform.smoothscale(img, size)
    return img

class ImageButton:
    def __init__(self, path, center_pos, scale=1.0):
        img = load_image(path, None, alpha=True)
        if img is None:
            # bouton fallback
            self.image = pygame.Surface((260, 60), pygame.SRCALPHA)
            self.image.fill((80, 80, 90, 220))
        else:
            if scale != 1.0:
                w, h = img.get_size()
                img = pygame.transform.smoothscale(img, (int(w * scale), int(h * scale)))
            self.image = img

        self.rect = self.image.get_rect(center=center_pos)

    def draw(self, screen):
        screen.blit(self.image, self.rect)

    def clicked(self, event):
        return (event.type == pygame.MOUSEBUTTONDOWN and event.button == 1 and self.rect.collidepoint(event.pos))

class Menu:
    def __init__(self):
        self.bg_raw = load_image(MENU_BG, None, alpha=True)
        if self.bg_raw is None:
            self.bg = None
            self.bg_rect = None
        else:
            # cover (remplit l'écran sans déformer)
            bw, bh = self.bg_raw.get_size()
            scale = max(WIDTH / bw, HEIGHT / bh)
            new_size = (int(bw * scale), int(bh * scale))
            self.bg = pygame.transform.smoothscale(self.bg_raw, new_size)
            self.bg_rect = self.bg.get_rect(center=(WIDTH // 2, HEIGHT // 2))

        cx = WIDTH // 2
        self.btn_facile = ImageButton(BTN_FACILE, (cx, 280))
        self.btn_normal = ImageButton(BTN_NORMAL, (cx, 360))
        self.btn_difficile = ImageButton(BTN_DIFFICILE, (cx, 440))

        self.overlay = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
        self.overlay.fill((0, 0, 0, 120))

    def handle_event(self, event):
        if self.btn_facile.clicked(event):
            return "FACILE"
        if self.btn_normal.clicked(event):
            return "NORMAL"
        if self.btn_difficile.clicked(event):
            return "DIFFICILE"
        return None

    def draw(self, screen):
        screen.fill((0, 0, 0))
        if self.bg:
            screen.blit(self.bg, self.bg_rect)
            screen.blit(self.overlay, (0, 0))
        else:
            # fallback si pas d'image
            screen.fill((10, 10, 15))

        draw_text(screen, "ESCAPE - MANOIR", 56, WIDTH // 2, 120, (240, 240, 240), center=True)
        draw_text(screen, "Clique une difficulté", 28, WIDTH // 2, 200, (220, 220, 220), center=True)

        self.btn_facile.draw(screen)
        self.btn_normal.draw(screen)
        self.btn_difficile.draw(screen)
