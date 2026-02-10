# main.py
import pygame
from settings import WIDTH, HEIGHT, FPS, TITLE
from menu import Menu
from game import Game
from data.maps import get_map_by_difficulty

def main():
    pygame.init()
    pygame.display.set_caption(TITLE)
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    clock = pygame.time.Clock()

    state = "MENU"
    menu = Menu()
    game = None

    running = True
    while running:
        dt = clock.tick(FPS) / 1000.0
        keys = pygame.key.get_pressed()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
                continue

            if state == "MENU":
                choice = menu.handle_event(event)
                if choice:
                    rooms, start_room, fear_mult = get_map_by_difficulty(choice)
                    game = Game(rooms, start_room, fear_mult=fear_mult)
                    game.ui.push_message(f"Difficulté: {choice}", duration=2.5, fear_gain=0)
                    state = "GAME"
            else:
                game.handle_event(event)

        if state == "MENU":
            menu.draw(screen)
        else:
            game.update(dt, keys)
            game.draw(screen)

        pygame.display.flip()

    pygame.quit()

if __name__ == "__main__":
    main()
