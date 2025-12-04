# -- Imports
import math

# -- Constants

FRAME_RATE: int = 50
TILE_SIZE: int = 40
BULLET_SPEED: int = 12
SHOOT_DELAY: int = 300 # Dynamic settings
TANK_NORMAL_MAX_SPEED: float = 3.0 # Dynamic settings
TANK_ACCELERATION: float = TANK_NORMAL_MAX_SPEED * 0.12 
FOV = math.pi / 2
CASTED_RAYS = 150
MAX_DEPTH = 250 # Dynamic settings
RESPAWN_PROTECTION = 2500
AI_DIFFICULTY: float = 1.0 # Dynamic settings

COLLISION_TYPE = {
    "player": 1,
    "bullet": 2,
    "wooden_box": 3,
    "stone_box": 4,
    "metal_box": 5,
    "barrier": 6,
    "raycast": 7
}