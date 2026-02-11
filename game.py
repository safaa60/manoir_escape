# game.py
import os
import pygame
from settings import WIDTH, HEIGHT, GAME_H, PLAYER_SPEED, PLAYER_SIZE, IMG_DIR
from ui import UI

def load_image(path, size=None, alpha=True):
    if not os.path.exists(path):
        return None
    img = pygame.image.load(path)
    img = img.convert_alpha() if alpha else img.convert()
    if size:
        img = pygame.transform.smoothscale(img, size)
    return img

class Game:
    def __init__(self, rooms, start_room, total_time):
        self.rooms = rooms
        self.room = start_room
        self.time_left = float(total_time)

        self.ui = UI()
        self.inventory = []

        self.player = pygame.Rect(80, 300, PLAYER_SIZE[0], PLAYER_SIZE[1])

        self.state = "PLAY"

        self.transition_t = 0.0
        self.transition_to = None

        self.room_bg_cache = {}
        self.sprite_cache = {}

        # tailles d’affichage (OK pour images 500x500)
        self.SIZE_ITEM = (64, 64)
        self.SIZE_CRATE = (90, 90)
        self.SIZE_PLATE = (90, 90)

        # ✅ sprite du joueur (optionnel)
        self.player_img = None
        player_path = os.path.join(IMG_DIR, "player", "player.png")
        if os.path.exists(player_path):
            self.player_img = load_image(player_path, size=PLAYER_SIZE, alpha=True)

        self.update_objective_text()
        self.ui.message("Bouge avec WASD et appuie sur E près d'un objet.", 4)

    def current(self):
        return self.rooms[self.room]

    def room_bg(self, filename):
        if filename in self.room_bg_cache:
            return self.room_bg_cache[filename]
        path = os.path.join(IMG_DIR, "rooms", filename)
        img = load_image(path, size=(WIDTH, GAME_H), alpha=False)
        self.room_bg_cache[filename] = img
        return img

    def sprite(self, folder, filename, size):
        key = (folder, filename, size)
        if key in self.sprite_cache:
            return self.sprite_cache[key]
        path = os.path.join(IMG_DIR, folder, filename)
        img = load_image(path, size=size, alpha=True)
        self.sprite_cache[key] = img
        return img

    # ---------- Objectifs ----------
    def update_objective_text(self):
        room = self.current()
        goals = room.get("goals", [])

        if not goals:
            self.ui.set_objective("Aller jusqu'a la sortie")
            return

        parts = []
        for g in goals:
            if g.startswith("pickup:"):
                parts.append(f"Ramasser {g.split(':',1)[1]} (E)")
            elif g.startswith("plates:"):
                parts.append("Pousser les caisses sur les plaques")
        self.ui.set_objective(" + ".join(parts))

    def goals_done(self):
        room = self.current()
        for g in room.get("goals", []):
            if g.startswith("pickup:"):
                name = g.split(":", 1)[1]
                if name not in self.inventory:
                    return False
            elif g.startswith("plates:"):
                needed = int(g.split(":", 1)[1])
                if self.count_plates_covered() < needed:
                    return False
        return True

    def count_plates_covered(self):
        room = self.current()
        count = 0
        for p in room.get("plates", []):
            for o in room.get("objects", []):
                if o["rect"].colliderect(p["rect"]):
                    count += 1
                    break
        return count

    def start_transition(self, next_room):
        self.transition_to = next_room
        self.transition_t = 1.2
        self.ui.message(f"Piece terminee -> {next_room}", 1.2)

    # ---------- Update ----------
    def update(self, dt, keys):
        self.ui.update(dt)

        if self.state != "PLAY":
            return

        # timer
        self.time_left -= dt
        if self.time_left <= 0:
            self.time_left = 0
            self.state = "GAME_OVER"
            self.ui.message("Temps ecoule... defaite.", 5)
            return

        # transition
        if self.transition_t > 0:
            self.transition_t -= dt
            if self.transition_t <= 0 and self.transition_to:
                self.room = self.transition_to
                self.transition_to = None
                self.update_objective_text()
                if self.room == "Sortie":
                    self.state = "WIN"
                    self.ui.message("Victoire !", 5)
            return

        # déplacement (même si règles affichées, tu peux jouer)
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

        self.move_and_push(int(dx), int(dy))

        # passage automatique si objectifs ok
        if self.goals_done():
            nxt = self.current().get("next_room")
            if nxt:
                self.start_transition(nxt)

    # ---------- collisions ----------
    def move_and_push(self, dx, dy):
        room = self.current()
        walls = room["walls"]
        objects = room.get("objects", [])

        self.player.x += dx
        self.resolve_walls(walls)
        self.push_objects(objects, dx, 0, walls)

        self.player.y += dy
        self.resolve_walls(walls)
        self.push_objects(objects, 0, dy, walls)

    def resolve_walls(self, walls):
        for w in walls:
            if self.player.colliderect(w):
                if self.player.centerx < w.centerx:
                    self.player.right = w.left
                else:
                    self.player.left = w.right
                if self.player.centery < w.centery:
                    self.player.bottom = w.top
                else:
                    self.player.top = w.bottom
        self.player.clamp_ip(pygame.Rect(0, 0, WIDTH, GAME_H))

    def push_objects(self, objects, dx, dy, walls):
        if dx == 0 and dy == 0:
            return
        for obj in objects:
            r = obj["rect"]
            if self.player.colliderect(r):
                old = r.copy()
                r.x += dx
                r.y += dy

                for w in walls:
                    if r.colliderect(w):
                        r.update(old)
                        return

                for other in objects:
                    if other is not obj and r.colliderect(other["rect"]):
                        r.update(old)
                        return

    # ---------- events ----------
    def handle_event(self, event):
        if event.type == pygame.KEYDOWN and event.key == pygame.K_e:
            self.try_interact()

    def try_interact(self):
        room = self.current()
        for it in list(room.get("items", [])):
            if self.player.colliderect(it["rect"]):
                self.inventory.append(it["name"])
                room["items"].remove(it)
                self.ui.message(f"Recupere: {it['name']}", 2)
                self.update_objective_text()
                return
        self.ui.message("Approche-toi d'un objet et appuie sur E.", 2)

    # ---------- draw ----------
    def draw(self, screen):
        room = self.current()

        bg = self.room_bg(room["bg"])
        screen.fill((10, 10, 10))
        if bg:
            screen.blit(bg, (0, 0))

        # plaques
        for p in room.get("plates", []):
            img = self.sprite("objects", p["sprite"], self.SIZE_PLATE)
            if img:
                screen.blit(img, img.get_rect(center=p["rect"].center))

        # caisses
        for o in room.get("objects", []):
            img = self.sprite("objects", o["sprite"], self.SIZE_CRATE)
            if img:
                screen.blit(img, img.get_rect(center=o["rect"].center))

        # items
        for it in room.get("items", []):
            img = self.sprite("items", it["sprite"], self.SIZE_ITEM)
            if img:
                screen.blit(img, img.get_rect(center=it["rect"].center))

        # ✅ joueur (sprite si dispo, sinon cercle)
        if self.player_img:
            screen.blit(self.player_img, self.player)
        else:
            pygame.draw.circle(screen, (230, 230, 230), self.player.center, 14)

        # fondu transition
        if self.transition_t > 0:
            alpha = int(255 * (self.transition_t / 1.2))
            fade = pygame.Surface((WIDTH, GAME_H), pygame.SRCALPHA)
            fade.fill((0, 0, 0, alpha))
            screen.blit(fade, (0, 0))

        self.ui.draw(screen, self.room, self.inventory, self.time_left, self.state)
