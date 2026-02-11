import pygame
from settings import WIDTH, HEIGHT, FPS, TITLE
from menu import Menu
from data.maps import get_map_by_difficulty
from game import Game

def main():
    pygame.init()
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption(TITLE)
    clock = pygame.time.Clock()

    menu = Menu()
    state = "MENU"
    game = None

    running = True
    while running:
        dt = clock.tick(FPS) / 1000.0

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
                continue

            if state == "MENU":
                choice = menu.handle_event(event)
                if choice:
                    rooms, start_room, total_time = get_map_by_difficulty(choice)
                    game = Game(rooms, start_room, total_time)
                    state = "GAME"
            else:
                game.handle_event(event)

        if state == "MENU":
            menu.draw(screen)
        else:
            keys = pygame.key.get_pressed()
            game.update(dt, keys)
            game.draw(screen)

        pygame.display.flip()

    pygame.quit()

if __name__ == "__main__":
    main()
