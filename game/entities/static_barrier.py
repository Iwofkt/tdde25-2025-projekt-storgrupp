import pymunk


class StaticBarrier:
    """ This class represents a barrier in the game, which is an object that
        cannot be crossed by tanks or boxes. It is represented as a line
        segment between two points (x1,y1) and (x2,y2) in the physic engine.
    """

    def __init__(self, x1, y1, x2, y2, space):
        """ Takes as parameters the two extremities of the barrier and the
            physic engine object (space). """

        # Create a static body for the barrier
        static_body = space.static_body
        # Create a line shape between the two points
        shape = pymunk.Segment(static_body, (x1, y1), (x2, y2), 0.0)
        shape.friction = 0.5
        shape.elasticity = 0.1
        space.add(shape)
