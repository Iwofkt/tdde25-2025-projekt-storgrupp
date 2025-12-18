import pygame
from typing import Callable, Tuple, Sequence


class Button:
    def __init__(
        self,
        text: str,
        x: int,
        y: int,
        width: int,
        height: int,
        action: Callable[[], None],
    ) -> None:
        self.rect = pygame.Rect(x, y, width, height)
        self.text: str = text
        self.action = action

    def draw(
        self,
        surface: pygame.Surface,
        font: pygame.font.Font,
        mouse_pos: Tuple[int, int],
    ) -> None:
        if self.rect.collidepoint(mouse_pos):
            color = (125, 125, 125)
        else:
            color = (255, 255, 255)

        pygame.draw.rect(surface, color, self.rect)

        text_surf = font.render(self.text, True, (0, 0, 0))
        text_rect = text_surf.get_rect(center=self.rect.center)

        surface.blit(text_surf, text_rect)

    def is_clicked(
        self, mouse_pos: Tuple[int, int], mouse_pressed: Sequence[bool]
    ) -> bool:
        return self.rect.collidepoint(mouse_pos) and mouse_pressed[0]
