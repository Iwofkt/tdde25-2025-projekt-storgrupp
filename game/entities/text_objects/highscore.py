from game.entities.text_objects.text_object import TextObject
import os


class Highscore(TextObject):
    # Path to highscore file in game/data directory
    HIGHSCORE_FILE = os.path.join("game", "data", "highscore.txt")
    DEFAULT_HIGHSCORE = 0

    def __init__(self):
        # Load the current highscore from file
        current_highscore = self._load_highscore()
        super().__init__(f"Highscore: {current_highscore}")
        self.score = current_highscore
        self.position = (5, 22)

    def _load_highscore(self):
        """Load highscore from file or return default if file doesn't exist"""
        try:
            # Create directory if it doesn't exist
            os.makedirs(os.path.dirname(self.HIGHSCORE_FILE), exist_ok=True)

            if os.path.exists(self.HIGHSCORE_FILE):
                with open(self.HIGHSCORE_FILE, 'r') as f:
                    content = f.read().strip()
                    return int(content) if content.isdigit() else self.DEFAULT_HIGHSCORE
            return self.DEFAULT_HIGHSCORE
        except (IOError, ValueError) as e:
            print(f"Error loading highscore: {e}")
            return self.DEFAULT_HIGHSCORE

    def _save_highscore(self, score):
        """Save highscore to file"""
        try:
            # Create directory if it doesn't exist
            os.makedirs(os.path.dirname(self.HIGHSCORE_FILE), exist_ok=True)

            with open(self.HIGHSCORE_FILE, 'w') as f:
                f.write(str(score))
        except IOError as e:
            print(f"Warning: Could not save highscore to {self.HIGHSCORE_FILE}: {e}")

    def update_score(self, new_score):
        """
        Update highscore if new_score is greater than current highscore.
        Returns True if highscore was updated, False otherwise.
        """
        if new_score > self.score:
            self.score = new_score
            self.text = f"High Score: {self.score}"
            self.update_text(self.text)
            self._save_highscore(new_score)
            return True
        return False

    def reset_highscore(self):
        """Reset highscore to default value"""
        self.score = self.DEFAULT_HIGHSCORE
        self.text = f"High Score: {self.score}"
        self.update_text(self.text)
        self._save_highscore(self.DEFAULT_HIGHSCORE)

    def get_highscore(self):
        """Get the current highscore without modifying it"""
        return self.score
