import settings
from game.utils import image_loader
import pygame


class Map:
    """
    An instance of Map is a blueprint for how the game map will look.
    """

    def __init__(
        self,
        width: int,
        height: int,
        boxes: list[list[int]],
        start_positions: list[list[int]],
        flag_position: list[int],
    ):
        """
        Takes as argument the size of the map (width, height), an array
        with the boxes type, the start position of tanks (start_positions)
        and the position of the flag (flag_position).
        """
        self.width = width
        self.height = height
        self.boxes = boxes
        self.start_positions = start_positions
        self.flag_position = flag_position

    def rect(self):
        return pygame.Rect(
            0,
            0,
            settings.TILE_SIZE * self.width,
            settings.TILE_SIZE * self.height,
        )

    def boxAt(self, x, y):
        """Return the type of the box at coordinates (x, y)."""
        return self.boxes[y][x]

    def reset(self):
        """Reset any map-specific state if needed."""
        pass
