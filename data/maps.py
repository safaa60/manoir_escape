# data/maps.py
from data.easy_level import easy_rooms

def get_map_by_difficulty(diff: str):
    # Niveau facile (10 minutes)
    if diff == "FACILE":
        rooms = easy_rooms()
        return rooms, "Entrée", 10 * 60

    # Pour l’instant, normal/difficile -> même map
    rooms = easy_rooms()
    return rooms, "Entrée", 10 * 60
