from game.entities.text_objects.text_object import TextObject


class Highscore(TextObject):
    def __init__(self):
        super().__init__("Highscore: 0")
        self.score = 0
        self.position = (5, 22)

    def update_score(self, points):
        """
        Update the value of high score, update text of the high score
        and render it
        """
        self.score += points
        self.text = f"High Score:{self.score}"
        self.update_text(self.text)
