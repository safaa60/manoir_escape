# game.py
import os
import pygame
from settings import WIDTH, GAME_H, PLAYER_SPEED, PLAYER_SIZE, IMG_DIR
from ui import UI

def load_image(path, size=None, alpha=True):
    if not os.path.exists(path):
        return None
    img = pygame.image.load(path)
    img = img.convert_alpha() if alpha else img.convert()
    if size:
        img = pygame.transform.smoothscale(img, size)
    return img

NOTE_TEXTS = {
    "Note": (
        "NOTE:\n"
        "Deux sceaux attendent deux poids.\n"
        "Quand les 2 caisses sont sur les 2 plaques,\n"
        "la piece suivante s'ouvrira."
    )
}

class Game:
    def __init__(self, rooms, start_room, total_time):
        self.rooms = rooms
        self.room = start_room

        self.total_time = float(total_time)
        self.time_left = float(total_time)

        self.ui = UI()
        self.inventory = []

        self.player = pygame.Rect(0, 0, PLAYER_SIZE[0], PLAYER_SIZE[1])

        self.state = "PLAY"  # PLAY / WIN / GAME_OVER
        self.transition_t = 0.0
        self.transition_to = None

        self.room_bg_cache = {}
        self.sprite_cache = {}

        self.SIZE_ITEM = (64, 64)
        self.SIZE_CRATE = (90, 90)
        self.SIZE_PLATE = (90, 90)

        # joueur sprite optionnel
        self.player_img = None
        player_path = os.path.join(IMG_DIR, "player", "player.png")
        if os.path.exists(player_path):
            self.player_img = load_image(player_path, size=PLAYER_SIZE, alpha=True)

        self.set_spawn_for_room(self.room)
        self.update_objective_text()

        # temps final (calculé à la fin)
        self.final_time_used = None

    def current(self):
        return self.rooms[self.room]

    def set_spawn_for_room(self, room_name):
        room = self.rooms[room_name]
        sx, sy = room.get("spawn", (120, 320))
        self.player.topleft = (sx, sy)
        self.player.clamp_ip(pygame.Rect(0, 0, WIDTH, GAME_H))

        for _ in range(30):
            if not any(self.player.colliderect(w) for w in room["walls"]):
                break
            self.player.x += 10
            self.player.y += 5
            self.player.clamp_ip(pygame.Rect(0, 0, WIDTH, GAME_H))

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

    # ---------- objectifs ----------
    def update_objective_text(self):
        room = self.current()

        # ✅ si Sortie: objectif = utiliser la clé sur la porte
        if self.room == "Sortie":
            self.ui.set_objective("Aller a la porte et utiliser la cle (E)")
            return

        goals = room.get("goals", [])
        if not goals:
            self.ui.set_objective("Continuer")
            return

        parts = []
        for g in goals:
            if g.startswith("pickup:"):
                parts.append(f"Ramasser {g.split(':',1)[1]} (E)")
            elif g.startswith("plates:"):
                parts.append("Pousser 2 caisses sur 2 plaques")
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

    # ---------- update ----------
    def update(self, dt, keys):
        self.ui.update(dt)

        if self.state != "PLAY":
            return

        self.time_left -= dt
        if self.time_left <= 0:
            self.time_left = 0
            self.state = "GAME_OVER"
            self.final_time_used = self.total_time
            self.ui.message("", 0)
            return

        # transition
        if self.transition_t > 0:
            self.transition_t -= dt
            if self.transition_t <= 0 and self.transition_to:
                self.room = self.transition_to
                self.transition_to = None
                self.set_spawn_for_room(self.room)
                self.update_objective_text()
            return

        # déplacements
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

        # passage auto (SAUF sur Sortie)
        if self.room != "Sortie" and self.goals_done():
            nxt = self.current().get("next_room")
            if nxt:
                self.start_transition(nxt)

    # ---------- mouvement ----------
    def move_and_push(self, dx, dy):
        room = self.current()
        walls = room["walls"]
        objects = room.get("objects", [])

        if dx != 0:
            old = self.player.copy()
            self.player.x += dx
            if any(self.player.colliderect(w) for w in walls):
                self.player = old
            else:
                self.push_objects(objects, dx, 0, walls)

        if dy != 0:
            old = self.player.copy()
            self.player.y += dy
            if any(self.player.colliderect(w) for w in walls):
                self.player = old
            else:
                self.push_objects(objects, 0, dy, walls)

        self.player.clamp_ip(pygame.Rect(0, 0, WIDTH, GAME_H))

    def push_objects(self, objects, dx, dy, walls):
        if dx == 0 and dy == 0:
            return
        for obj in objects:
            r = obj["rect"]
            if self.player.colliderect(r):
                old_r = r.copy()
                r.x += dx
                r.y += dy

                if any(r.colliderect(w) for w in walls):
                    r.update(old_r)
                    return

                for other in objects:
                    if other is obj:
                        continue
                    if r.colliderect(other["rect"]):
                        r.update(old_r)
                        return

    # ---------- events ----------
    def handle_event(self, event):
        if event.type != pygame.KEYDOWN:
            return

               # écran de fin
        if self.state in ("WIN", "GAME_OVER"):
            if event.key == pygame.K_RETURN:
                return "MENU"
            return None


        if event.key == pygame.K_e:
            self.try_interact()
        return None

    def try_interact(self):
        room = self.current()

        # ✅ si on est dans Sortie: utiliser clé sur la porte
        if self.room == "Sortie":
            door = room.get("door")
            if door and self.player.colliderect(door["rect"]):
                needed = door.get("needs_item")
                if needed in self.inventory:
                    self.state = "WIN"
                    self.final_time_used = self.total_time - self.time_left
                    self.ui.message("", 0)
                else:
                    self.ui.message("Il te manque la cle...", 2)
            else:
                self.ui.message("Va jusqu'a la porte (a droite) puis E.", 2)
            return

        # ramasser items
        for it in list(room.get("items", [])):
            if self.player.colliderect(it["rect"]):
                self.inventory.append(it["name"])
                room["items"].remove(it)
                if it["name"] in NOTE_TEXTS:
                    self.ui.message(NOTE_TEXTS[it["name"]], 8)
                else:
                    self.ui.message(f"Recupere: {it['name']}", 2)
                self.update_objective_text()
                return

        # relire note
        if "Note" in self.inventory:
            self.ui.message(NOTE_TEXTS["Note"], 8)
            return

        self.ui.message("Rien ici. Approche-toi d'un objet puis E.", 2)

    # ---------- draw ----------
    def draw(self, screen):
        room = self.current()

        bg = self.room_bg(room["bg"])
        screen.fill((10, 10, 10))
        if bg:
            screen.blit(bg, (0, 0))

        for p in room.get("plates", []):
            img = self.sprite("objects", p["sprite"], self.SIZE_PLATE)
            if img:
                screen.blit(img, img.get_rect(center=p["rect"].center))

        for o in room.get("objects", []):
            img = self.sprite("objects", o["sprite"], self.SIZE_CRATE)
            if img:
                screen.blit(img, img.get_rect(center=o["rect"].center))

        for it in room.get("items", []):
            img = self.sprite("items", it["sprite"], self.SIZE_ITEM)
            if img:
                screen.blit(img, img.get_rect(center=it["rect"].center))

        # joueur
        if self.player_img:
            screen.blit(self.player_img, self.player)
        else:
            pygame.draw.circle(screen, (230, 230, 230), self.player.center, 14)

        # fade transition
        if self.transition_t > 0:
            alpha = int(255 * (self.transition_t / 1.2))
            fade = pygame.Surface((WIDTH, GAME_H), pygame.SRCALPHA)
            fade.fill((0, 0, 0, alpha))
            screen.blit(fade, (0, 0))

        self.ui.draw(
            screen,
            self.room,
            self.inventory,
            self.time_left,
            self.state,
            final_time_used=self.final_time_used
        )
