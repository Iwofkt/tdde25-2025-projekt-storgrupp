import pygame
from typing import Tuple, Any


def render_text(
    screen: Any, text: str, size: int, pos: Tuple[int, int], color: Tuple[int, int, int]
) -> None:
    """Render and blit text to the provided screen.

    Args:
        screen: The pygame surface to blit to.
        text: Text to render.
        size: Font size.
        pos: (x, y) tuple where the text will be blitted.
        color: RGB color tuple.
    """
    font = pygame.font.SysFont(None, size)
    surface = font.render(text, True, color)
    screen.blit(surface, pos)
