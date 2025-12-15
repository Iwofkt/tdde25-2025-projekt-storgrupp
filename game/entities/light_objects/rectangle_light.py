from game.entities.light_objects.light_object import Light
import pygame
from pygame import BLEND_RGB_ADD
from typing import Tuple


class RectangleLight(Light):
    """Rectangular light source."""

    def __init__(
        self,
        position: Tuple[int, int],
        color: Tuple[int, int, int],
        size: Tuple[int, int],
        blend_mode: int = BLEND_RGB_ADD,
    ) -> None:

        self.width, self.height = size
        super().__init__(position, color, blend_mode)

    def _create_surface(self) -> pygame.Surface:
        surf = pygame.Surface((self.width, self.height), pygame.SRCALPHA)
        surf.fill(self.color)
        return surf

    def _get_blit_position(self) -> Tuple[int, int]:
        return self.position

    def update_size(self, new_size: Tuple[int, int]) -> None:
        """Rectangle-specific method to update size and recreate surface."""
        self.width, self.height = new_size
        self.surface = self._create_surface()
