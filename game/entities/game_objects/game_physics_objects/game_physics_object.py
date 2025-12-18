import settings
from game.entities.game_objects.game_object import GameObject
from game.utils import image_loader
import pymunk
import math
import pygame
from typing import Union

DEBUG = False  # Change this to set it in debug mode


def physics_to_display(
    x: Union[float, pymunk.Vec2d]
) -> Union[float, pymunk.Vec2d]:
    """Convert physics engine coordinates to display coordinates (pixels).

    Supports both scalar and Vec2d inputs.
    """
    return x * settings.TILE_SIZE


class GamePhysicsObject(GameObject):
    """Base class for objects that have a physical body in the physics engine.

    Examples: tanks, boxes.
    """

    def __init__(
        self,
        x: float,
        y: float,
        orientation: float,
        sprite: pygame.Surface,
        space: pymunk.Space,
        movable: bool,
    ) -> None:
        """Create a physics object.

        Args:
            x, y: initial position in physics coordinates.
            orientation: rotation in degrees.
            sprite: visual surface to render.
            space: pymunk.Space to attach the body/shape to.
            movable: whether the body is dynamic or static.
        """
        super().__init__(sprite)

        # Half dimensions of the object converted from screen coordinates
        # to physics coordinates
        half_width = 0.5 * self.sprite.get_width() / settings.TILE_SIZE
        half_height = 0.5 * self.sprite.get_height() / settings.TILE_SIZE

        # Physical objects have a rectangular shape; the points correspond
        # to the corners of that rectangle.
        points = [
            [-half_width, -half_height],
            [-half_width, half_height],
            [half_width, half_height],
            [half_width, -half_height],
        ]
        self.points = points
        # Create a body (the physical representation in the physics engine)
        if movable:
            # Create a movable object with some mass and moments
            # (considering the game is a top view game, with no gravity,
            # the mass is set to the same value for all objects)."""
            mass = 10
            moment = pymunk.moment_for_poly(mass, points)
            self.body = pymunk.Body(mass, moment)
        else:
            self.body = pymunk.Body(
                body_type=pymunk.Body.STATIC
            )  # Create a non movable (static) object

        self.body.position = x, y
        self.body.angle = math.radians(
            orientation
        )  # orientation is provided in degress, but pymunk expects radians.
        self.shape = pymunk.Poly(
            self.body, points
        )  # Create a polygon shape using the corner of the rectangle
        self.shape.parent = self

        # Set friction and elasticity values; these define interaction during
        # collisions (left commented out by default).
        # self.shape.friction = 0.5
        # self.shape.elasticity = 0.1

        # Add the object to the physic engine
        space.add(self.body, self.shape)

    def screen_position(self) -> pymunk.Vec2d:
        """Return the display position (pixels) for the object's body."""
        return physics_to_display(self.body.position)

    def screen_orientation(self) -> float:
        """Return rotation for rendering (degrees)."""
        return -math.degrees(self.body.angle)

    def update_screen(self, screen: pygame.Surface) -> None:
        super().update_screen(screen)
        # debug draw
        if DEBUG:
            ps = [self.body.position + p for p in self.points]

            ps = [physics_to_display(p) for p in ps]
            ps += [ps[0]]
            color = pygame.color.THECOLORS["red"]
            pygame.draw.lines(screen, color, False, ps, 1)
