from game.entities.light_objects.light_object import Light
import pygame
from pygame import BLEND_RGB_ADD
import math
from typing import Tuple


class CircleLight(Light):
    """Circular light source with soft edges."""

    def __init__(
        self,
        position: Tuple[int, int],
        color: Tuple[int, int, int],
        radius: int,
        blend_mode: int = BLEND_RGB_ADD,
    ) -> None:
        self.radius = radius
        super().__init__(position, color, blend_mode)

    def _create_surface(self) -> pygame.Surface:
        # Create surface with smooth alpha
        surf = pygame.Surface(
            (self.radius * 2, self.radius * 2), pygame.SRCALPHA
        )
        center = (self.radius, self.radius)

        # Create gradient falloff for soft edges
        for y in range(self.radius * 2):
            for x in range(self.radius * 2):
                # Calculate distance from center
                dx = x - center[0]
                dy = y - center[1]
                # distance (Pythagorean)
                distance = math.sqrt(dx * dx + dy * dy)

                if distance <= self.radius:
                    # Normalize distance (0 at center, 1 at edge)
                    normalized_dist = distance / self.radius

                    # Smooth falloff; fully bright in center,
                    # fading to transparent at edge
                    intensity = 1.0 - (normalized_dist**2)

                    # Calculate color with falloff
                    r = int(self.color[0] * intensity)
                    g = int(self.color[1] * intensity)
                    b = int(self.color[2] * intensity)
                    a = int(255 * intensity)

                    surf.set_at((x, y), (r, g, b, a))

        return surf

    def _get_blit_position(self) -> Tuple[int, int]:
        return self.position[0] - self.radius, self.position[1] - self.radius

    def update_radius(self, new_radius: int) -> None:
        """Circle-specific method to update radius and recreate surface."""
        self.radius = new_radius
        self.surface = self._create_surface()
