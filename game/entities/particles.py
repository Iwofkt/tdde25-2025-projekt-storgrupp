import math
import pygame
import pymunk
import random
from pygame import BLEND_RGB_ADD

import config.settings as settings
from typing import Tuple


def no_damping(
    body: pymunk.Body, gravity: pymunk.Vec2d, damping: float, dt: float
) -> None:
    """Apply gravity while ignoring damping (used for particles)."""
    pymunk.Body.update_velocity(body, gravity, 1.0, dt)


class Particle:
    """Lightweight particle with a physical body and a small render surface.

    Positions/velocities are stored in physics units (tiles). Render uses
    `settings.TILE_SIZE` to convert to pixels.
    """

    def __init__(
        self,
        space: pymunk.Space,
        color: Tuple[int, int, int, int],
        radius: int,
        position: Tuple[int, int],
        life_time: int = 0,
        spawn_area: Tuple[int, int] = (0, 0),
        mass: float = 0.00001,
        velocity: Tuple[float, float] = (0, 0),
    ) -> None:
        self.color = color
        self.blend_mode = BLEND_RGB_ADD

        self.radius = radius / settings.TILE_SIZE
        self.mass = mass
        self.moment = pymunk.moment_for_circle(self.mass, 0, self.radius)

        self.body = pymunk.Body(self.mass, self.moment)
        self.body.position = pymunk.Vec2d(
            random.uniform(position[0], position[0] + spawn_area[0]),
            random.uniform(position[1], position[1] + spawn_area[1]),
        )
        self.set_velocity(velocity[0], velocity[1])
        self.body.velocity_func = no_damping

        self.shape = pymunk.Circle(self.body, self.radius)
        self.shape.elasticity = 0.8
        self.shape.friction = 0

        self.space = space
        self.space.add(self.body, self.shape)

        self.surface = self._create_surface()

        self.life_time = life_time
        self.age = 0

    def _create_surface(self) -> pygame.Surface:
        """Create a visible circle surface with alpha transparency."""
        size = int((self.radius * settings.TILE_SIZE) * 2)
        surf = pygame.Surface((size, size), pygame.SRCALPHA)
        center = (size // 2, size // 2)
        pygame.draw.circle(surf, self.color, center, size // 2)
        return surf

    def _get_blit_position(self) -> Tuple[float, float]:
        """Convert pymunk coords (in tiles) to screen coords (in pixels)."""
        return (
            self.body.position.x * settings.TILE_SIZE
            - self.surface.get_width() / 2,
            self.body.position.y * settings.TILE_SIZE
            - self.surface.get_height() / 2,
        )

    def rand_velocity(self) -> None:
        """Assign a small random velocity to the particle."""
        angle = random.uniform(0, math.pi * 2)
        speed = random.uniform(0, 0.5)  # tile units per second
        self.set_velocity(angle, speed)

    def set_velocity(self, angle: float, speed: float) -> None:
        self.body.velocity = pymunk.Vec2d(0, speed).rotated(angle)

    def update_screen(self, screen: pygame.Surface) -> None:
        """Draw the particle on the given screen surface."""
        blit_pos = self._get_blit_position()
        screen.blit(self.surface, blit_pos, special_flags=self.blend_mode)

    def update(self, dt: float) -> bool:
        """Update particle logic.

        Returns True if the particle should be destroyed.
        """
        if self.life_time > 0:
            self.age += dt
            if self.age >= self.life_time:
                return True  # kill particle
        return False
