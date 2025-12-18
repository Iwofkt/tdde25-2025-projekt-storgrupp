import settings
from game.entities.game_objects.game_object import GameObject
import pymunk
from game.utils import image_loader
from typing import Union
import pygame


def physics_to_display(
    x: Union[float, pymunk.Vec2d]
) -> Union[float, pymunk.Vec2d]:
    """Convert physics coordinates to display coordinates (pixels)."""
    return x * settings.TILE_SIZE


class GameVisibleObject(GameObject):
    """Base for visible-only objects (no physical body).

    Examples: flags, background bases.
    """

    def __init__(self, x: float, y: float, sprite: pygame.Surface) -> None:
        """Create a visible object located at (x, y) in physics coords."""
        self.x: float = x
        self.y: float = y
        self.orientation: float = 0.0
        super().__init__(sprite)

    def screen_position(self) -> pymunk.Vec2d:
        """Return the display position for rendering."""
        return physics_to_display(pymunk.Vec2d(self.x, self.y))

    def screen_orientation(self) -> float:
        """Return rotation for rendering (degrees)."""
        return self.orientation
