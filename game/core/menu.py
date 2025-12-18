import pygame
from typing import Any

import settings
from game.entities import button, input_field
from game.utils import image_loader


class Menu:
    """
    UI state for menus, containing buttons and input fields.

    The `Menu` object is a lightweight container used by `Game` to render
    and handle input in menu-like states (main menu, settings, map selector).
    """

    def __init__(self) -> None:
        self.font = pygame.font.SysFont(None, 36)

        # Load menu background
        self.background = image_loader.get_menu_background()

        # -- MAIN MENU INIT -- #
        # Initialise the main menu buttons
        self.menu_buttons = [
            button.Button("Play", 187, 170, 126, 50, "GAME"),
            button.Button("Map Selector", 150, 250, 200, 50, "MAP_SELECTOR"),
            button.Button("Settings", 170, 330, 160, 50, "SETTINGS"),
        ]

        # --SETTINGS INIT -- #
        # Settings buttons and input fields
        self.settings_buttons = [
            button.Button("<-", 30, 30, 50, 50, "MENU"),
            button.Button("Apply", 200, 370, 100, 50, "APPLY"),
        ]

        self.settings_inputs: dict[str, Any] = {
            "SHOOT_DELAY": input_field.InputField(
                260, 120, 150, 40, text=str(settings.SHOOT_DELAY), placeholder="Delay"
            ),
            "TANK_MAX_SPEED": input_field.InputField(
                260,
                180,
                150,
                40,
                text=str(settings.TANK_NORMAL_MAX_SPEED),
                placeholder="Max Speed",
            ),
            "MAX_DEPTH": input_field.InputField(
                260, 240, 150, 40, text=str(settings.MAX_DEPTH), placeholder="Depth"
            ),
            "AI_DIFFICULTY": input_field.InputField(
                260,
                300,
                150,
                40,
                text=str(settings.AI_DIFFICULTY),
                placeholder="AI Difficulty",
            ),
        }

        # -- MAP SELECTOR INIT -- #

        # Map selector buttons
        self.map_selector_buttons = [
            button.Button("<-", 30, 30, 50, 50, "MENU"),
            button.Button("Map 1", 50, 100, 100, 50, ["GAME", 0]),
            button.Button("Map 2", 260, 100, 100, 50, ["GAME", 1]),
            button.Button("Map 3", 50, 200, 100, 50, ["GAME", 2]),
            button.Button("Map 4", 260, 200, 100, 50, ["GAME", 3]),
            button.Button("Map 5", 50, 300, 100, 50, ["GAME", 4]),
            button.Button("Map 6", 260, 300, 100, 50, ["GAME", 5]),
            button.Button("Map 7", 50, 395, 100, 50, ["GAME", 6]),
            button.Button("Map 8", 260, 395, 100, 50, ["GAME", 7]),
        ]

    # --- Main menu helpers
    def draw_main_menu(self, screen: Any) -> None:
        """Draw the main menu (title and main buttons)."""
        # draw background stretched to the screen size if available
        if getattr(self, "background", None) is not None:
            bg = pygame.transform.scale(self.background, screen.get_size())
            screen.blit(bg, (0, 0))
        from game.utils.helpers import render_text

        render_text(screen, "SIB", 50, (220, 85), (255, 125, 125))
        render_text(screen, "Capture The Flag Edition", 30, (130, 125), (255, 255, 255))
        for btn in self.menu_buttons:
            btn.draw(screen, self.font, pygame.mouse.get_pos())

    def detect_main_action(self, mouse_pos, mouse_pressed):
        """Return the action of a clicked main-menu button, or None."""
        for btn in self.menu_buttons:
            if btn.is_clicked(mouse_pos, mouse_pressed):
                return btn.action
        return None

    # --- Settings helpers
    def process_settings_events(self, events) -> None:
        """Forward pygame events to the settings input fields."""
        for event in events:
            for field in self.settings_inputs.values():
                field.handle_event(event)

    def detect_settings_action(self, mouse_pos, mouse_pressed):
        for btn in self.settings_buttons:
            if btn.is_clicked(mouse_pos, mouse_pressed):
                return btn.action
        return None

    def draw_settings(self, screen: Any) -> None:
        from game.utils.helpers import render_text

        # draw background stretched to the screen size if available
        if getattr(self, "background", None) is not None:
            bg = pygame.transform.scale(self.background, screen.get_size())
            screen.blit(bg, (0, 0))

        render_text(screen, "Settings", 42, (190, 40), (255, 255, 255))

        label_font = pygame.font.SysFont(None, 28)
        sd_label = label_font.render("Shoot Delay:", True, (255, 255, 255))
        tms_label = label_font.render("Tank Max Speed:", True, (255, 255, 255))
        md_label = label_font.render("Max Depth:", True, (255, 255, 255))
        ad_label = label_font.render("AI Difficulty:", True, (255, 255, 255))
        screen.blit(sd_label, (60, 130))
        screen.blit(tms_label, (60, 190))
        screen.blit(md_label, (60, 250))
        screen.blit(ad_label, (60, 310))

        for key in ("SHOOT_DELAY", "TANK_MAX_SPEED", "MAX_DEPTH", "AI_DIFFICULTY"):
            self.settings_inputs[key].draw(screen, self.font)

        for btn in self.settings_buttons:
            btn.draw(screen, self.font, pygame.mouse.get_pos())

    # --- Map selector helpers
    def draw_map_selector(self, screen: Any) -> None:
        from game.utils.helpers import render_text

        # draw background stretched to the screen size if available
        if getattr(self, "background", None) is not None:
            bg = pygame.transform.scale(self.background, screen.get_size())
            screen.blit(bg, (0, 0))

        render_text(screen, "Map Selector", 42, (155, 40), (255, 255, 255))
        for btn in self.map_selector_buttons:
            btn.draw(screen, self.font, pygame.mouse.get_pos())

    def detect_map_action(self, mouse_pos, mouse_pressed):
        for btn in self.map_selector_buttons:
            if btn.is_clicked(mouse_pos, mouse_pressed):
                return btn.action
        return None

    def map_preview(self, screen: Any, map_obj, pos_x, pos_y, scale=5) -> None:
        """Draw a small preview of a `map_obj` at the given screen position."""
        tile_size = scale

        colors = {
            0: (30, 30, 30),
            1: (87, 89, 91),
            2: (152, 79, 9),
            3: (180, 180, 180),
        }

        for y, row in enumerate(map_obj.boxes):
            for x, box_type in enumerate(row):
                color = colors.get(box_type, (200, 200, 200))
                pygame.draw.rect(
                    screen,
                    color,
                    pygame.Rect(
                        pos_x + x * tile_size,
                        pos_y + y * tile_size,
                        tile_size,
                        tile_size,
                    ),
                )
