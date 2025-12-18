import math

# Dynamic settings
SHOOT_DELAY: int = 300
TANK_NORMAL_MAX_SPEED: float = 3.0
MAX_DEPTH = 250
AI_DIFFICULTY: float = 1.0

# Constants
MENU_WIDTH: int = 500  # in pixels
MENU_HEIGH: int = 450  # in pixels
FRAME_RATE: int = 50  # frames per second
TILE_SIZE: int = 40  # pixels per tile
BULLET_SPEED: int = 12
TANK_ACCELERATION: float = TANK_NORMAL_MAX_SPEED * 0.12
FOV: float = math.pi / 2
CASTED_RAYS: int = 150
RESPAWN_PROTECTION: int = 2500  # time in milliseconds

COLLISION_TYPE = {
    "player": 1,
    "bullet": 2,
    "wooden_box": 3,
    "stone_box": 4,
    "metal_box": 5,
    "barrier": 6,
    "raycast": 7,
}
