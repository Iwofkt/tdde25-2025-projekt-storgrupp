from game.entities.game_objects.game_object import GameObject

import pymunk
from game.utils import image_loader

def physics_to_display(x):
    """ This function is used to convert coordinates in the physic engine into the display coordinates """
    return x * image_loader.TILE_SIZE


class GameVisibleObject(GameObject):
    """ This class extends GameObject for object that are visible on screen but have no physical representation (bases and flag) """

    def __init__(self, x, y, sprite):
        """ It takes argument the coordinates (x,y) and the sprite. """
        self.x = x
        self.y = y
        self.orientation = 0
        super().__init__(sprite)

    def screen_position(self):
        """ Overwrite from GameObject """
        return physics_to_display(pymunk.Vec2d(self.x, self.y))

    def screen_orientation(self):
        """ Overwrite from GameObject """
        return self.orientation