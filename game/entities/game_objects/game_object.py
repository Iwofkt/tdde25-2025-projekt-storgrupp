import pygame
import pymunk


class GameObject:
    """Base visual object.

    Subclasses must implement:
    - `screen_position() -> pymunk.Vec2d` returning display position in pixels
    - `screen_orientation() -> float` returning rotation in degrees
    """

    def __init__(self, sprite: pygame.Surface) -> None:
        self.sprite: pygame.Surface = sprite

    def update(self) -> None:
        """Tick/update called by the world each frame. Override when needed."""
        return

    def post_update(self) -> None:
        """Called after all `update()` calls.

        Useful when an object needs to react to changes in other objects.
        """
        return

    def update_screen(self, screen: pygame.Surface) -> None:
        """Render the object's sprite on `screen` using position and rotation.

        This implementation handles centering the sprite around the reported
        screen position.
        """
        sprite = self.sprite

        p: pymunk.Vec2d = self.screen_position()
        sprite = pygame.transform.rotate(sprite, self.screen_orientation())

        # Compute offset from sprite center to top-left for correct blit
        offset = pymunk.Vec2d(*sprite.get_size()) / 2.0
        p = p - offset
        screen.blit(sprite, p)
