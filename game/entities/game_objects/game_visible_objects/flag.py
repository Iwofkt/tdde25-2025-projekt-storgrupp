from game.entities.game_objects.game_visible_objects.game_visible_object import GameVisibleObject
from game.utils import image_loader
from config.settings import TILE_SIZE

class Flag(GameVisibleObject):
    """ This class extends GameVisibleObject for representing flags."""

    def __init__(self, x, y):
        self.is_on_tank = False
        super().__init__(x, y, image_loader.get_flag())

        self.follow = None

    def post_update(self):
        self.follow.position = (self.x * TILE_SIZE, self.y * TILE_SIZE)

