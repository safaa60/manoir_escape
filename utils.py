# utils.py
import pygame

def draw_text(surface, text, size, x, y, color=(240, 240, 240), center=False):
    font = pygame.font.Font(None, size)
    img = font.render(text, True, color)
    rect = img.get_rect()
    if center:
        rect.center = (x, y)
    else:
        rect.topleft = (x, y)
    surface.blit(img, rect)
    return rect
