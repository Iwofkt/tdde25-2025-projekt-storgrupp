# -- Imports
import math

# -- Constants

FRAME_RATE: int = 50
TILE_SIZE: int = 40
BULLET_SPEED: int = 12
SHOOT_DELAY: int = 200
TANK_ACCELERATION: float = 3.4
TANK_NORMAL_MAX_SPEED: float = 50.0
FOV = math.pi / 2
CASTED_RAYS = 150
MAX_DEPTH = 250
RESPAWN_PROTECTION = 2500

COLLISION_TYPE = {
    "player": 1,
    "bullet": 2,
    "wooden_box": 3,
    "stone_box": 4,
    "metal_box": 5,
    "barrier": 6
}