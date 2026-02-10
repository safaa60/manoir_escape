# data/maps.py
import copy
from data.rooms import ROOMS as BASE_ROOMS

def get_map_by_difficulty(diff: str):
    rooms = copy.deepcopy(BASE_ROOMS)

    if diff == "FACILE":
        start_room = "Entrée"
        fear_mult = 0.7
        return rooms, start_room, fear_mult

    if diff == "NORMAL":
        start_room = "Couloir"
        fear_mult = 1.0
        return rooms, start_room, fear_mult

    # DIFFICILE
    start_room = "Sous-sol"
    fear_mult = 1.3
    return rooms, start_room, fear_mult
