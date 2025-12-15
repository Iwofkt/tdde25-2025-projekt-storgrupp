from game.entities.text_objects.text_object import TextObject


class Score(TextObject):
    def __init__(self) -> None:
        super().__init__("Score: 0")
        self.score: int = 0
        self.position = (5, 3)

    def update_score(self, points: int) -> None:
        """Add `points` to the score and update the rendered text."""
        self.score += points
        self.text = f"Score:{self.score}"
        self.update_text(self.text)

    def reset_score(self) -> None:
        """Reset score to zero and update the text surface."""
        self.score = 0
        self.text = f"Score:{self.score}"
        self.update_text(self.text)

    def get_score(self):
        return self.score
