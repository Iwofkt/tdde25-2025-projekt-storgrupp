import pymunk
from config.settings import COLLISION_TYPE
from typing import Tuple


class StaticBarrier:
    """Impassable line segment placed in the physics space.

    The barrier is represented as a zero-thickness segment between two
    physics coordinates (x1, y1) and (x2, y2).
    """

    def __init__(
        self,
        x1: float,
        y1: float,
        x2: float,
        y2: float,
        space: pymunk.Space,
    ) -> None:
        """Create the barrier and add its shape to `space`."""

        # Use the static body of the space for immovable barriers
        self.body = space.static_body
        self.shape = pymunk.Segment(self.body, (x1, y1), (x2, y2), 0.0)
        self.shape.friction = 0.5
        self.shape.elasticity = 0.1
        self.shape.collision_type = COLLISION_TYPE["barrier"]
        space.add(self.shape)
