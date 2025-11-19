import pymunk
from config.settings import COLLISION_TYPE


class StaticBarrier:
    """
    This class represents a barrier in the game, which is an object that
        cannot be crossed by tanks or boxes. It is represented as a line
        segment between two points (x1,y1) and (x2,y2) in the physic engine.
    """

    def __init__(self, x1, y1, x2, y2, space):
        """
        Takes as parameters the two extremities of the barrier and the
            physic engine object (space).
        """

        # Create a static body for the barrier
        self.body = space.static_body
        self.shape = pymunk.Segment(self.body, (x1, y1), (x2, y2), 0.0)
        self.shape.friction = 0.5
        self.shape.elasticity = 0.1
        self.shape.collision_type = COLLISION_TYPE["barrier"]
        space.add(self.shape)
