import pygame


class TextObject:
    def __init__(self, text: str = "", color: tuple = (255, 255, 255)):
        self.font: pygame.font.Font = pygame.font.SysFont("Garamond", 18)
        self.text: str = text
        self.color: tuple = color
        self.text_obj: pygame.Surface = self.font.render(
            self.text, True, self.color
            )
        self.position: tuple[int, int] = (0, 0)

    def update_screen(self, screen: pygame.Surface):
        """
        Update the screen by drawing the text surface on the given parameter surface
        """
        screen.blit(self.text_obj, self.position)

    def update_text(self, text: str):
        """
        Update the value of score, update text surface of the score
        """
        self.text = text
        self.text_obj = self.font.render(self.text, True, self.color)
