import pygame


class TextObject:
    def __init__(self, text: str = "", color: tuple = (255, 255, 255)) -> None:
        self.font: pygame.font.Font = pygame.font.SysFont("Garamond", 18)
        self.text: str = text
        self.color: tuple = color
        self.text_obj: pygame.Surface = self.font.render(self.text, True, self.color)
        self.position: tuple[int, int] = (0, 0)

    def update_screen(self, screen: pygame.Surface) -> None:
        """Draw the current text surface at `self.position` on `screen`."""
        screen.blit(self.text_obj, self.position)

    def update_text(self, text: str) -> None:
        """Set `text` and re-render the surface used for display."""
        self.text = text
        self.text_obj = self.font.render(self.text, True, self.color)
