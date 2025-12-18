from game.entities.game_objects.game_visible_objects.game_visible_object import (
    GameVisibleObject,
)


class Base(GameVisibleObject):
    """This class extends GameVisibleObject for representing bases."""

    def __init__(self, x, y, sprite):
        super().__init__(x, y, sprite)
