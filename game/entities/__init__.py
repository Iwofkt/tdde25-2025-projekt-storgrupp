# Import all public classes
from game.entities.game_objects.game_physics_objects import box, tank
from game.entities.game_objects.game_visible_objects import base, flag
from game.entities.lights import rectangle_light, circle_light


# Define what's available when someone imports from entities
__all__ = [
    "box",
    "tank",
    "base",
    "flag",
    "rectangle_light",
    "circle_light"
]
