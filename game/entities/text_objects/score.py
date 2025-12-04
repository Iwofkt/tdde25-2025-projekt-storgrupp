from game.entities.text_objects.text_object import TextObject


class Score(TextObject):

    def __init__(self):
        super().__init__("Score: 0")
        self.score = 0
        self.position = (5, 3) # threeee is the magic number!

    def update_score(self, points):
        """
        Update the value of score, update text of the score and render it
        """
        self.score += points
        self.text = f"Score:{self.score}"
        self.update_text(self.text)

    def reset_score(self):
        self.score = 0
        self.text = f"Score:{self.score}"
        self.update_text(self.text)