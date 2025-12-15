from game.entities.game_objects.game_visible_objects.game_visible_object import (
    GameVisibleObject,
)
from game.utils import image_loader
from config.settings import TILE_SIZE
from typing import Any


class Flag(GameVisibleObject):
    """Flag object that can be carried by tanks or stay on the map."""

    def __init__(self, x: float, y: float) -> None:
        self.is_on_tank: bool = False
        super().__init__(x, y, image_loader.get_flag())

        self.follow: Any = None

    def post_update(self) -> None:
        if self.follow is not None:
            self.follow.position = (self.x * TILE_SIZE, self.y * TILE_SIZE)
