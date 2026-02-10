# game.py
import pygame
from settings import WIDTH, HEIGHT, UI_HEIGHT, PLAYER_SPEED, PLAYER_SIZE, WHITE, GRAY, GREEN, RED
from utils import draw_text
from ui import UI
from data.puzzles import PUZZLES

class Inventory:
    def __init__(self):
        self.items = []

    def has(self, item_name):
        return item_name in self.items

    def add(self, item_name):
        if item_name not in self.items:
            self.items.append(item_name)

class Player:
    def __init__(self, x, y):
        self.rect = pygame.Rect(x, y, PLAYER_SIZE[0], PLAYER_SIZE[1])

    def move(self, dx, dy, walls):
        self.rect.x += dx
        for w in walls:
            if self.rect.colliderect(w):
                if dx > 0: self.rect.right = w.left
                if dx < 0: self.rect.left = w.right

        self.rect.y += dy
        for w in walls:
            if self.rect.colliderect(w):
                if dy > 0: self.rect.bottom = w.top
                if dy < 0: self.rect.top = w.bottom

class Game:
    def __init__(self, rooms, start_room, fear_mult=1.0):
        self.rooms = rooms
        self.fear_mult = fear_mult

        self.ui = UI()
        self.inventory = Inventory()

        self.room_name = start_room
        self.player = Player(80, 320)

        self.awaiting_code = None
        self.code_buffer = ""

        self._reposition_after_room_change()

    def current_room(self):
        return self.rooms[self.room_name]

    def _fear(self, amount):
        return int(amount * self.fear_mult)

    def update(self, dt, keys):
        self.ui.update(dt)
        if self.awaiting_code:
            return

        speed = PLAYER_SPEED * dt
        dx = dy = 0
        if keys[pygame.K_w] or keys[pygame.K_UP]:
            dy -= speed
        if keys[pygame.K_s] or keys[pygame.K_DOWN]:
            dy += speed
        if keys[pygame.K_a] or keys[pygame.K_LEFT]:
            dx -= speed
        if keys[pygame.K_d] or keys[pygame.K_RIGHT]:
            dx += speed

        room = self.current_room()
        self.player.move(int(dx), int(dy), room["walls"])

    def try_pickup(self):
        room = self.current_room()
        for it in list(room["items"]):
            if self.player.rect.colliderect(it["rect"]):
                self.inventory.add(it["name"])
                room["items"].remove(it)
                self.ui.push_message(f"Objet récupéré: {it['name']}", fear_gain=self._fear(2))
                return
        self.ui.push_message("Rien à ramasser ici.", duration=1.2)

    def try_exit(self):
        room = self.current_room()
        for ex in room["exits"]:
            if self.player.rect.colliderect(ex["rect"]):
                if ex.get("locked"):
                    lock_id = ex.get("lock_id")
                    lock = room["locks"].get(lock_id)

                    if not lock:
                        self.ui.push_message("La porte résiste...", fear_gain=self._fear(3))
                        return

                    if lock["type"] == "key":
                        req = lock["required_item"]
                        if self.inventory.has(req):
                            ex["locked"] = False
                            self.ui.push_message("La clé tourne... *clic*", fear_gain=self._fear(5))
                        else:
                            self.ui.push_message(lock["fail_msg"], fear_gain=self._fear(4))
                            return

                    elif lock["type"] == "code":
                        self.awaiting_code = lock_id
                        self.code_buffer = ""
                        self.ui.push_message("Entre le code (3 chiffres) puis Entrée.", duration=2.0, fear_gain=self._fear(6))
                        return

                self.room_name = ex["to"]
                self.ui.push_message(f"Tu entres dans: {self.room_name}", fear_gain=self._fear(2))
                self._reposition_after_room_change()
                return

        self.ui.push_message("Aucune sortie ici.", duration=1.2)

    def _reposition_after_room_change(self):
        if self.room_name == "Entrée":
            self.player.rect.topleft = (80, 320)
        elif self.room_name == "Couloir":
            self.player.rect.topleft = (80, 240)
        elif self.room_name == "Cuisine":
            self.player.rect.topleft = (480, 380)
        elif self.room_name == "Bibliothèque":
            self.player.rect.topleft = (120, 240)
        elif self.room_name == "Sous-sol":
            self.player.rect.topleft = (120, 240)

    def handle_event(self, event):
        if event.type != pygame.KEYDOWN:
            return

        # mode code
        if self.awaiting_code:
            if event.key == pygame.K_ESCAPE:
                self.awaiting_code = None
                self.code_buffer = ""
                self.ui.push_message("Tu recules... Le clavier se tait.", duration=1.5, fear_gain=self._fear(2))
                return

            if event.key == pygame.K_BACKSPACE:
                self.code_buffer = self.code_buffer[:-1]
                return

            if event.key == pygame.K_RETURN:
                self._submit_code()
                return

            if event.unicode.isdigit() and len(self.code_buffer) < 3:
                self.code_buffer += event.unicode
            return

        # normal
        if event.key == pygame.K_e:
            self.try_pickup()
        elif event.key == pygame.K_SPACE:
            self.try_exit()
        elif event.key == pygame.K_h:
            self.ui.push_message("Commandes: WASD/Flèches bouger | E ramasser | ESPACE porte | H aide", duration=3)

    def _submit_code(self):
        room = self.current_room()
        lock = room["locks"].get(self.awaiting_code)
        puzzle = PUZZLES.get(lock["puzzle_id"])

        if self.code_buffer == puzzle["solution"]:
            for ex in room["exits"]:
                if ex.get("lock_id") == self.awaiting_code:
                    ex["locked"] = False
            self.ui.push_message("Le clavier bip... la porte s'ouvre.", fear_gain=self._fear(10))
            self.awaiting_code = None
            self.code_buffer = ""
        else:
            self.ui.push_message("Mauvais code. Un souffle froid passe...", fear_gain=self._fear(12))
            self.code_buffer = ""

    def draw(self, screen):
        room = self.current_room()
        screen.fill(room["bg_color"])

        game_area = pygame.Rect(0, 0, WIDTH, HEIGHT - UI_HEIGHT)

        for w in room["walls"]:
            if w.colliderect(game_area):
                pygame.draw.rect(screen, GRAY, w)

        for ex in room["exits"]:
            col = RED if ex.get("locked") else GREEN
            pygame.draw.rect(screen, col, ex["rect"])

        for it in room["items"]:
            pygame.draw.rect(screen, (200, 200, 120), it["rect"])
            draw_text(screen, "!", 26, it["rect"].x + 8, it["rect"].y + 2, (20, 20, 20))

        pygame.draw.rect(screen, WHITE, self.player.rect)

        if self.awaiting_code:
            overlay = pygame.Surface((WIDTH, HEIGHT - UI_HEIGHT), pygame.SRCALPHA)
            overlay.fill((0, 0, 0, 190))
            screen.blit(overlay, (0, 0))
            draw_text(screen, "CLAVIER ANCIEN", 44, WIDTH // 2, 140, WHITE, center=True)
            draw_text(screen, f"CODE: {self.code_buffer}", 46, WIDTH // 2, 220, WHITE, center=True)
            draw_text(screen, "(Entrée valider | Echap annuler)", 26, WIDTH // 2, 280, (200, 200, 200), center=True)

        self.ui.draw(screen, self.inventory, self.room_name)
