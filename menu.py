# menu.py
import pygame
from settings import WIDTH, HEIGHT, MENU_BG, BTN_FACILE, BTN_NORMAL, BTN_DIFFICILE
from utils import draw_text

class ImageButton:
    def __init__(self, image_path, center_pos, scale=1.0):
        img = pygame.image.load(image_path).convert_alpha()
        if scale != 1.0:
            w, h = img.get_size()
            img = pygame.transform.smoothscale(img, (int(w * scale), int(h * scale)))
        self.image = img
        self.rect = self.image.get_rect(center=center_pos)

    def draw(self, screen):
        screen.blit(self.image, self.rect)

    def is_clicked(self, event):
        return (
            event.type == pygame.MOUSEBUTTONDOWN
            and event.button == 1
            and self.rect.collidepoint(event.pos)
        )

class Menu:
    def __init__(self):
        # charge fond (même s'il est transparent)
        raw_bg = pygame.image.load(MENU_BG).convert_alpha()
        bg_w, bg_h = raw_bg.get_size()

        # cover (remplir sans déformer)
        scale = max(WIDTH / bg_w, HEIGHT / bg_h)
        new_size = (int(bg_w * scale), int(bg_h * scale))
        self.bg = pygame.transform.smoothscale(raw_bg, new_size)
        self.bg_rect = self.bg.get_rect(center=(WIDTH // 2, HEIGHT // 2))

        # boutons (écartés pour éviter chevauchement)
        cx = WIDTH // 2
        self.btn_facile = ImageButton(BTN_FACILE, (cx, 260), scale=1.0)
        self.btn_normal = ImageButton(BTN_NORMAL, (cx, 360), scale=1.0)
        self.btn_difficile = ImageButton(BTN_DIFFICILE, (cx, 460), scale=1.0)

        # debug hitbox (mets True si tu veux voir les rectangles cliquables)
        self.debug = False

        # overlay sombre pour "faire un fond" même si l'image est transparente
        self.dark_overlay = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
        self.dark_overlay.fill((0, 0, 0, 180))  # 180 = intensité

    def handle_event(self, event):
        if event.type == pygame.KEYDOWN and event.key == pygame.K_F1:
            self.debug = not self.debug

        if self.btn_facile.is_clicked(event):
            return "FACILE"
        if self.btn_normal.is_clicked(event):
            return "NORMAL"
        if self.btn_difficile.is_clicked(event):
            return "DIFFICILE"
        return None

    def draw(self, screen):
        # 1) vrai fond plein écran (pas de damier)
        screen.fill((10, 10, 15))

        # 2) on ajoute un voile sombre (ambiance horror)
        screen.blit(self.dark_overlay, (0, 0))

        # 3) on dessine ton PNG (même transparent)
        screen.blit(self.bg, self.bg_rect)

        # 4) on ajoute un voile léger pour rendre lisible
        screen.blit(self.dark_overlay, (0, 0))

        # 5) boutons
        self.btn_facile.draw(screen)
        self.btn_normal.draw(screen)
        self.btn_difficile.draw(screen)

        draw_text(screen, "Choisis une difficulté", 30, WIDTH // 2, HEIGHT - 40, (240, 240, 240), center=True)
        draw_text(screen, "F1: debug hitbox", 20, 10, 10, (200, 200, 200), center=False)

        # debug rectangles cliquables
        if self.debug:
            pygame.draw.rect(screen, (255, 0, 0), self.btn_facile.rect, 2)
            pygame.draw.rect(screen, (255, 0, 0), self.btn_normal.rect, 2)
            pygame.draw.rect(screen, (255, 0, 0), self.btn_difficile.rect, 2)
