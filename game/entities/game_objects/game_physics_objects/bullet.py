import pymunk
import config.settings as settings
from typing import Optional

from game.entities.game_objects.game_physics_objects.game_physics_object import (
    GamePhysicsObject,
)


class Bullet(GamePhysicsObject):
    """Simple bullet object that moves at a fixed speed in its forward dir."""

    def __init__(
        self,
        x: float,
        y: float,
        orientation: float,
        sprite: object,
        bullet_speed: float,
        space: pymunk.Space,
    ) -> None:
        super().__init__(x, y, orientation, sprite, space, True)
        self.shape.collision_type = settings.COLLISION_TYPE["bullet"]

        self.follow: Optional[object] = None
        self.bullet_speed: float = bullet_speed

    def update(self) -> None:
        """Update bullet velocity each tick."""
        self.body.velocity = pymunk.Vec2d(0, self.bullet_speed).rotated(
            self.body.angle
        )
