import pymunk


class StaticBarrier:
    """ This class represents a barrier in the game, which is an object that
        cannot be crossed by tanks or boxes. It is represented as a line
        segment between two points (x1,y1) and (x2,y2) in the physic engine.
    """

    def __init__(self, x1, y1, x2, y2, space):
        """ Takes as parameters the two extremities of the barrier and the
            physic engine object (space). """
        
        self.ssh = [None] # Dags att lägga till kanske simon??

        # Create a static body for the barrier
        # Use the space's shared static body and store references on the
        # instance so callers can clean up the shape later.
        self.body = space.static_body
        # Create a line shape between the two points and attach it to the
        # shared static body. Keep a reference so it can be removed later.
        self.shape = pymunk.Segment(self.body, (x1, y1), (x2, y2), 0.0)
        self.shape.friction = 0.5
        self.shape.elasticity = 0.1
        # Add only the shape to the space (body is the shared static_body)
        space.add(self.shape)
