import pygame
from typing import Any, Iterable, List

import settings
from game.utils import image_loader


class Renderer:
    """Responsible for drawing the game world to the screen.

    The renderer caches a background surface (the tiled grass) for the
    current map to avoid rebuilding it each frame.
    """

    def __init__(self, screen: Any, current_map: Any) -> None:
        self.screen = screen
        self.current_map = current_map
        self.background = self._create_background()

    def _create_background(self) -> pygame.Surface:
        """Build and return a background Surface tiled with the grass image."""
        background = pygame.Surface(self.screen.get_size())

        for x in range(self.current_map.width):
            for y in range(self.current_map.height):
                background.blit(
                    image_loader.get_grass(),
                    (x * settings.TILE_SIZE, y * settings.TILE_SIZE),
                )

        return background

    def render(
        self,
        game_objects: Iterable[Any],
        lights_list: Iterable[Any],
        text_list: Iterable[Any],
        particle_list: Iterable[Any],
        boxes_list: Iterable[Any],
        tanks_list: List[Any],
    ) -> None:
        """Draw the entire scene to the screen.

        The order of drawing is: background, game objects, particles, boxes,
        lights, text, and finally flip the display buffer.
        """
        self.background = self._create_background()
        self.screen.blit(self.background, (0, 0))

        # Draw game objects; tanks respect their `show` flag
        for obj in game_objects:
            if obj in tanks_list:
                if getattr(obj, "show", True):
                    obj.update_screen(self.screen)
            else:
                obj.update_screen(self.screen)

        for particle in particle_list:
            particle.update_screen(self.screen)

        for box in boxes_list:
            box.update_screen(self.screen)

        for light in lights_list:
            light.update_screen(self.screen)

        for text in text_list:
            text.update_screen(self.screen)

        pygame.display.flip()
