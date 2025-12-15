import pygame
from typing import Optional, Union


class InputField:
    """Simple text input field.

    Differences from Button:
    - Shows editable text; has an active mode when clicked.
    - Helper functions to read the value as int/float.
    """

    def __init__(
        self,
        x: int,
        y: int,
        width: int,
        height: int,
        text: str = "",
        placeholder: str = "",
        is_float: bool = False,
    ) -> None:
        self.rect = pygame.Rect(x, y, width, height)
        self.text: str = text
        self.placeholder: str = placeholder
        self.is_float: bool = is_float

        self.active: bool = False
        self.color_inactive = (255, 255, 255)
        self.color_active = (200, 200, 200)
        self.border_color = (0, 0, 0)

        # Font created on first draw when a surface/font exists
        self.font: Optional[pygame.font.Font] = None

    def handle_event(
        self, event: pygame.event.Event, y_offset: int = 0
    ) -> None:
        """
        Hantera musklick och tangenttryckningar.

        - Klick i rutan: togglar active.
        - När active: skriver/ta bort tecken.
        """
        if event.type == pygame.MOUSEBUTTONDOWN:
            # Aktivera/deaktivera om man klickar i rutan.
            # Vi använder en temporär rect som är förskjuten med y_offset
            shifted = self.rect.move(0, y_offset)
            if shifted.collidepoint(event.pos):
                self.active = not self.active
            else:
                self.active = False

        if event.type == pygame.KEYDOWN and self.active:
            if event.key == pygame.K_RETURN:
                # Avsluta redigering på enter
                self.active = False
            elif event.key == pygame.K_BACKSPACE:
                self.text = self.text[:-1]
            else:
                # Allow most printable characters. Can restrict further here.
                self.text += event.unicode

    def draw(
        self,
        surface: pygame.Surface,
        font: pygame.font.Font,
        y_offset: int = 0,
    ) -> None:
        """Rita input-fältet.

        Fungerar likt Button.draw men visar texten/placeholdern.
        """
        if self.font is None:
            self.font = font

        # Rita med en förskjuten rect så att fältet kan scrollas vertikalt
        draw_rect = self.rect.move(0, y_offset)

        # Fyllnad
        color = self.color_active if self.active else self.color_inactive
        pygame.draw.rect(surface, color, draw_rect)

        # Kant
        pygame.draw.rect(surface, self.border_color, draw_rect, 2)

        # Text eller placeholder
        display_text = self.text if self.text else self.placeholder
        text_color = (0, 0, 0) if self.text else (120, 120, 120)

        text_surf = self.font.render(display_text, True, text_color)
        text_rect = text_surf.get_rect(
            midleft=(draw_rect.x + 5, draw_rect.centery)
        )
        surface.blit(text_surf, text_rect)

    def get_raw_text(self) -> str:
        return self.text.strip()

    def get_value(self) -> Optional[Union[int, float]]:
        """Try to parse content as `int` or `float`.

        Returns `None` if empty or conversion fails.
        """
        txt = self.get_raw_text()
        if not txt:
            return None

        try:
            if self.is_float:
                return float(txt)
            return int(txt)
        except ValueError:
            return None
