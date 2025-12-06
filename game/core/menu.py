import pygame

from config import settings
from game.entities.text_objects import button
from game.entities.text_objects import input_field



class Menu:
    def __init__(self):
        self.font = pygame.font.SysFont(None, 36)

        # -- Initialise the buttons
        self.menu_buttons = [
            button.Button("Play", 187, 150, 126, 50, "GAME"),
            button.Button("Map Selector", 150, 230, 200, 50, "MAP_SELECTOR"),
            button.Button("Settings", 170, 310, 160, 50, "SETTINGS")
        ]

        # -- Initialise the settings buttons and input fields
        self.settings_buttons = [
            button.Button("<-", 30, 30, 50, 50, "MENU"),
            button.Button("Apply", 200, 370, 100, 50, "APPLY")
        ]

        self.settings_inputs = {
            "SHOOT_DELAY": input_field.InputField(260, 120, 150, 40, text=str(settings.SHOOT_DELAY),
                                                  placeholder="Delay"),
            "TANK_MAX_SPEED": input_field.InputField(260, 180, 150, 40, text=str(settings.TANK_NORMAL_MAX_SPEED),
                                                     placeholder="Max Speed"),
            "MAX_DEPTH": input_field.InputField(260, 240, 150, 40, text=str(settings.MAX_DEPTH), placeholder="Depth"),
            "AI_DIFFICULTY": input_field.InputField(260, 300, 150, 40, text=str(settings.AI_DIFFICULTY),
                                                    placeholder="AI Difficulty")
        }

        # -- Initialise the map selector buttons
        self.map_selector_buttons = [
            button.Button("<-", 30, 30, 50, 50, "MENU"),
            button.Button("Map 1", 50, 100, 100, 50, ["GAME", 0]),
            button.Button("Map 2", 260, 100, 100, 50, ["GAME", 1]),
            button.Button("Map 3", 50, 200, 100, 50, ["GAME", 2]),
            button.Button("Map 4", 260, 200, 100, 50, ["GAME", 3]),
            button.Button("Map 5", 50, 300, 100, 50, ["GAME", 4]),
            button.Button("Map 6", 260, 300, 100, 50, ["GAME", 5]),
            button.Button("Map 7", 50, 400, 100, 50, ["GAME", 6]),
            button.Button("Map 8", 260, 400, 100, 50, ["GAME", 7])
        ]