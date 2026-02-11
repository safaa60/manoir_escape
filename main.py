# main.py
import pygame

from settings import WIDTH, HEIGHT, FPS, TITLE
from menu import Menu
from game import Game
from data.maps import get_map_by_difficulty


def main():
    pygame.init()
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption(TITLE)
    clock = pygame.time.Clock()

    state = "MENU"   # "MENU" ou "GAME"
    menu = Menu()
    game = None

    running = True
    while running:
        dt = clock.tick(FPS) / 1000.0
        keys = pygame.key.get_pressed()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

            if state == "MENU":
                diff = menu.handle_event(event)  # doit renvoyer "FACILE"/"NORMAL"/"DIFFICILE" ou None
                if diff:
                    rooms, start_room, total_time = get_map_by_difficulty(diff)
                    game = Game(rooms, start_room, total_time)
                    state = "GAME"

            elif state == "GAME":
                action = game.handle_event(event)
                if action == "MENU":
                    menu = Menu()
                    game = None
                    state = "MENU"

        if state == "MENU":
            menu.draw(screen)
        else:
            game.update(dt, keys)
            game.draw(screen)

        pygame.display.flip()

    pygame.quit()


if __name__ == "__main__":
    main()
