from game.entities.game_objects.game_physics_objects.game_physics_object import GamePhysicsObject
from game.utils import image_loader
from config.settings import COLLISION_TYPE

class Box(GamePhysicsObject):
    """ This class extends the GamePhysicsObject to handle box objects. """

    def __init__(self, x, y, sprite, movable, space, destructable):
        """ It takes as arguments the coordinate of the starting position of the box (x,y) and the box model (boxmodel). """
        super().__init__(x, y, 0, sprite, space, movable)
        self.destructable = destructable

        if destructable and movable:
            self.shape.collision_type = COLLISION_TYPE["wooden_box"]
        elif not movable:
            self.shape.collision_type = COLLISION_TYPE["stone_box"]
        else:
            self.shape.collision_type = COLLISION_TYPE["metal_box"]

def get_box_with_type(x, y, type, space):
    """ Create a box with the correct type at coordinate x, y.
        - type == 1 create a rock box
        - type == 2 create a wood box
        - type == 3 create a metal box
        Other values of type are invalid
    """
    (x, y) = (x + 0.5, y + 0.5)  # Offsets the coordinate to the center of the tile
    if type == 1:  # Creates a non-movable non-destructable rockbox
        return Box(x, y, image_loader.get_rockbox(), False, space, False)
    if type == 2:  # Creates a movable destructable woodbox
        return Box(x, y,  image_loader.get_woodbox(), True, space, True)
    if type == 3:  # Creates a movable non-destructable metalbox
        return Box(x, y, image_loader.get_metalbox(), True, space, False)
