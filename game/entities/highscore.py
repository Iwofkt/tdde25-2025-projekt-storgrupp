import pygame


class Highscore:
    def __init__(self):
        "Made a highscore"
        self.highscore = 0
        self.font = pygame.font.SysFont("Arial", 18)
        self.highscore_text = f"Highscore:{self.highscore}"
        self.color = (255, 255, 255)
        self.text = self.font.render(self.highscore_text, True, self.color)
        self.position = (5,15)

    def update_screen(self, screen):
        """Show the text on the screen"""
        blit_pos = self._get_blit_position()
        screen.blit(self.text, blit_pos)


    def _get_blit_position(self):
        """Default implementation - subclasses should override this"""
        return self.position


    def update_score(self, value):
        """Update the value of highscore, update text of the highscore and render it"""
        self.highscore += value
        self.highscore_text = f"Highscore:{self.highscore}"
        self.text = self.font.render(self.highscore_text, True, self.color)