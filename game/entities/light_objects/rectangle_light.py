from game.entities.light_objects.light_object import Light
import pygame
from pygame import BLEND_RGB_ADD


class RectangleLight(Light):
    """Rectangular light source"""

    def __init__(
            self,
            position: tuple[int, int],
            color,
            size,
            blend_mode: int = BLEND_RGB_ADD
            ):

        self.width, self.height = size
        super().__init__(position, color, blend_mode)

    def _create_surface(self):
        surf = pygame.Surface((self.width, self.height))
        surf.fill(self.color)
        return surf

    def _get_blit_position(self):
        return self.position

    def update_size(self, new_size):
        """Rectangle-specific method to update size"""
        self.width, self.height = new_size
        self.surface = self._create_surface()
