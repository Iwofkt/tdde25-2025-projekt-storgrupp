import pygame


class Score:
    def __init__(self):
        print("made a score")
        self.score = 0
        self.font = pygame.font.SysFont("Arial", 18)
        self.score_text = f"Score:{self.score}"
        self.color = (255, 255, 255)
        self.text = self.font.render(self.score_text, True, self.color)
        self.position = (5,3)


    def update_screen(self, screen):
        """Show the text on the screen"""
        blit_pos = self._get_blit_position()
        screen.blit(self.text, blit_pos)


    def _get_blit_position(self):
        """Default implementation - subclasses should override this"""
        return self.position


    def update_score(self, value):
        """Update the value of score, update text of the score and render it"""
        self.score += value
        self.score_text = f"Score:{self.score}"
        self.text = self.font.render(self.score_text, True, self.color)
