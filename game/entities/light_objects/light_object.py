import pygame
from pygame import BLEND_RGB_ADD
from config.settings import TILE_SIZE
from typing import Tuple


class Light:
    """Base class for all lights.

    `position` is stored in pixel coordinates (converted from tile coords using
    `TILE_SIZE`).
    """

    def __init__(
        self,
        position: Tuple[float, float],
        color: Tuple[int, int, int],
        blend_mode: int = BLEND_RGB_ADD,
    ) -> None:
        self.position = (position[0] * TILE_SIZE, position[1] * TILE_SIZE)
        self.color = color
        self.blend_mode = blend_mode
        self.surface = self._create_surface()

    def _create_surface(self) -> pygame.Surface:
        """Default implementation - subclasses should override this.

        Returns a minimal surface to avoid errors when not overridden.
        """
        surf = pygame.Surface((10, 10), pygame.SRCALPHA)
        return surf

    def update_screen(self, screen: pygame.Surface) -> None:
        """Draw the light on `screen` using the configured blend mode."""
        blit_pos = self._get_blit_position()
        screen.blit(self.surface, blit_pos, special_flags=self.blend_mode)

    def _get_blit_position(self) -> Tuple[float, float]:
        """Return top-left blit position (defaults to `self.position`)."""
        return self.position

    def update_position(self, new_position: Tuple[float, float]) -> None:
        """Update the pixel position of the light."""
        self.position = new_position

    def update_color(self, new_color: Tuple[int, int, int]) -> None:
        """Update the color and regenerate the surface."""
        self.color = new_color
        self.surface = self._create_surface()
