import pygame
from pygame import BLEND_RGB_ADD, BLEND_RGB_SUB
from config.settings import TILE_SIZE

class Light:
    """Base class for all lights"""

    def __init__(self, position, color, blend_mode=BLEND_RGB_ADD):
        self.position = (position[0] * TILE_SIZE, position[1] * TILE_SIZE)
        self.color = color
        self.blend_mode = blend_mode
        self.surface = self._create_surface()

    def _create_surface(self):
        """Default implementation - subclasses should override this"""
        # Return a small default surface so it doesn't crash
        surf = pygame.Surface((10, 10), pygame.SRCALPHA)
        surf.fill((255, 0, 0))  # Red so you notice if this gets drawn
        return surf

    def update_screen(self, screen):
        """Draw the light on the screen"""
        blit_pos = self._get_blit_position()
        screen.blit(self.surface, blit_pos, special_flags=self.blend_mode)

    def _get_blit_position(self):
        """Default implementation - subclasses should override this"""
        return self.position

    def update_position(self, new_position):
        """Update the position of the light"""
        self.position = new_position

    def update_color(self, new_color):
        """Update the color of the light and regenerate the surface"""
        self.color = new_color
        self.surface = self._create_surface()