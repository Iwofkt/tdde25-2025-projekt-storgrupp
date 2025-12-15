from game.entities.game_objects.game_physics_objects.game_physics_object import (
    GamePhysicsObject,
)
from game.utils import image_loader
from config.settings import COLLISION_TYPE
import pygame
import pymunk
from typing import Optional


class Box(GamePhysicsObject):
    """Box object placed on the map. Can be destructable or not.

    Collision type depends on `movable` and `destructable` flags.
    """

    def __init__(
        self,
        x: float,
        y: float,
        sprite: pygame.Surface,
        movable: bool,
        space: pymunk.Space,
        destructable: bool,
    ) -> None:
        """Create a box at physics coordinates ``x, y``."""
        super().__init__(x, y, 0, sprite, space, movable)
        self.destructable = destructable

        if destructable and movable:
            self.shape.collision_type = COLLISION_TYPE["wooden_box"]
        elif not movable:
            self.shape.collision_type = COLLISION_TYPE["stone_box"]
        else:
            self.shape.collision_type = COLLISION_TYPE["metal_box"]


def get_box_with_type(
    x: float, y: float, type: int, space: pymunk.Space
) -> Optional[Box]:
    """Create a box of a given `type` at tile coordinates (x, y).

    Types: 1==rock (stone), 2==wood, 3==metal.
    Returns a `Box` instance or `None` for invalid types.
    """
    (x, y) = (x + 0.5, y + 0.5)  # center of the tile
    if type == 1:
        return Box(x, y, image_loader.get_rockbox(), False, space, False)
    if type == 2:
        return Box(x, y, image_loader.get_woodbox(), True, space, True)
    if type == 3:
        return Box(x, y, image_loader.get_metalbox(), True, space, False)
    return None
