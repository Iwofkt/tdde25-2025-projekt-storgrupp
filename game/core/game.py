import pygame
import pymunk
from config.settings import FRAME_RATE
from .game_world import GameWorld
from .renderer import Renderer
from .input_handler import InputHandler
from .collision_handler import CollisionHandler
from ..maps import tilemaps as maps
from game.entities.text_objects import button
from game.maps.tilemaps import map0, map1, map2, map3, map4, map5, map6, map7


class Game:
    def __init__(self):

        # ----- Initialisation ----- #

        # -- Initialise the display
        pygame.init()
        self.current_state = "MENU"

        self.MENU_WIDTH, self.MENU_HEIGHT = 500, 450
        self.screen = pygame.display.set_mode((self.MENU_WIDTH, self.MENU_HEIGHT))
        self.font = pygame.font.SysFont(None, 36)

        # -- Initialise the buttons
        self.menu_buttons = [
            button.Button("Play", 187, 150, 126, 50, "GAME"),
            button.Button("Map Selector", 150, 230, 200, 50, "MAP_SELECTOR"),
            button.Button("Settings", 170, 310, 160, 50, "SETTINGS")
        ]

        self.settings_buttons = [
            button.Button("<-", 50, 30, 50, 50, "MENU"),
            button.Button("bla bal", 150, 100, 200, 50, "MAP_SELECTOR"),
            button.Button("bla", 170, 180, 160, 50, "SETTINGS")
        ]

        self.map_selector_buttons = [
            button.Button("<-", 50, 30, 50, 50, "MENU"),
            button.Button("Map 1", 50, 90, 100, 50, "MAP_SELECTOR"),
            button.Button("Map 2", 260, 90, 100, 50, "MAP_SELECTOR"),
            button.Button("Map 3", 50, 190, 100, 50, "MAP_SELECTOR"),
            button.Button("Map 4", 260, 190, 100, 50, "MAP_SELECTOR"),
            button.Button("Map 5", 50, 290, 100, 50, "MAP_SELECTOR"),
            button.Button("Map 6", 260, 290, 100, 50, "MAP_SELECTOR"),
            button.Button("Map 7", 50, 390, 100, 50, "MAP_SELECTOR"),
            button.Button("Map 8", 260, 390, 100, 50, "MAP_SELECTOR"),
        ]
        
        # -- Initialise the physics engine
        self.space = pymunk.Space()
        self.space.gravity = (0.0, 0.0)  # No gravity in top-down view
        self.space.damping = 0.1  # Adds friction to the ground for all objects

        # -- Initialize the components
        self.game_world = None
        self.renderer = None
        self.input_handler = InputHandler(self.space, None)
        self.collision_handler = CollisionHandler(self.space, None)

        # -- Initialise the clock
        self.clock = pygame.time.Clock()
        self.skip_update = 0

    # ----- Main Loop -----#

    def run(self):
        while self.input_handler.running:
            if self.current_state == "MENU":
                self.run_menu()
            elif self.current_state == "SETTINGS":
                self.run_settings()
            elif self.current_state == "MAP_SELECTOR":
                self.run_map_selector()
            elif self.current_state == "GAME":
                self.run_game()

            # Control the game frame rate
            self.clock.tick(FRAME_RATE)
            
    def run_menu(self):
        self.input_handler.handle_menu()

        mouse_pos = pygame.mouse.get_pos()
        mouse_pressed = pygame.mouse.get_pressed()

        for btn in self.menu_buttons:
            if btn.is_clicked(mouse_pos, mouse_pressed):
                if btn.action == "GAME":
                    self.start_game()
                else:
                    self.current_state = btn.action
        
        self.screen.fill((30, 30, 30))

        title_font = pygame.font.SysFont(None, 42)
        title_surface = title_font.render("Capture The Flag", True, (255, 125, 125))
        self.screen.blit(title_surface, (130, 50))

        for btn in self.menu_buttons:
            btn.draw(self.screen, self.font, mouse_pos)

        pygame.display.flip()

    def run_settings(self):
        self.input_handler.handle_menu()

        mouse_pos = pygame.mouse.get_pos()
        mouse_pressed = pygame.mouse.get_pressed()

        for btn in self.settings_buttons:
            if btn.is_clicked(mouse_pos, mouse_pressed):
                self.current_state = btn.action
        
        self.screen.fill((30, 30, 30))
        for btn in self.settings_buttons:
            btn.draw(self.screen, self.font, mouse_pos)

        pygame.display.flip()

    def run_map_selector(self):
        self.input_handler.handle_menu()

        mouse_pos = pygame.mouse.get_pos()
        mouse_pressed = pygame.mouse.get_pressed()

        for btn in self.map_selector_buttons:
            if btn.is_clicked(mouse_pos, mouse_pressed):
                self.current_state = btn.action
        
        self.screen.fill((30, 30, 30))
        for btn in self.map_selector_buttons:
            btn.draw(self.screen, self.font, mouse_pos)

        title_font = pygame.font.SysFont(None, 42)
        title_surface = title_font.render("Map Selector", True, (255, 125, 125))
        self.screen.blit(title_surface, (130, 40))

        self.maps_list = [map0, map1, map2, map3, map4, map5, map6, map7]

        self.map_preview(map0, 180, 90, scale = 5.5)
        self.map_preview(map1, 380, 90, scale = 4.5)
        self.map_preview(map2, 170, 195, scale = 7)
        self.map_preview(map3, 380, 190, scale = 4)
        self.map_preview(map4, 170, 290, scale = 5.5)
        self.map_preview(map5, 380, 290, scale=4.5)
        self.map_preview(map6, 170, 390, scale=3.35)
        self.map_preview(map7, 380, 390, scale=2)

        pygame.display.flip()

    def start_game(self):
        self.current_map = maps.randomMap()

        self.screen = pygame.display.set_mode(self.current_map.rect().size)

        self.game_world = GameWorld(self.current_map, self.space)
        self.renderer = Renderer(self.screen, self.current_map)

        self.input_handler.game_world = self.game_world
        self.collision_handler.game_world = self.game_world

        self.current_state = "GAME"


    def run_game(self):
        player_tank = self.game_world.get_player_tank()
        self.input_handler.handle_game(player_tank)

        # -- Update physics
        self.skip_update = self.game_world.update_physics(self.skip_update)

        # Check collisions and update the objects position
        self.space.step(1 / FRAME_RATE)

        # Post-update and check win condition
        if self.game_world.post_update():
            # Update the score by 1, when win
            self.game_world.text_list[0].update_score(1)
            self.game_world.text_list[1].update_score(1)

            # Reset the map
            self.game_world.reset_map()

            self.current_map = self.game_world.current_map

            self.screen = pygame.display.set_mode(self.current_map.rect().size)

            self.renderer = Renderer(self.screen, self.current_map)

        # -- Update ai
        for ai in self.game_world.ai_list:
            ai.decide()

        # -- Update Display
        self.renderer.render(
            self.game_world.game_objects_list,
            self.game_world.lights_list,
            self.game_world.text_list,
            self.game_world.particles_list,
            self.game_world.boxes_list
        )


    def map_preview(self, map_obj, pos_x, pos_y, scale=5):
        tile_size = scale 

        colors = {
            0: (50, 50, 50),     # Empty tile
            1: (100, 100, 100),  # Wall
            2: (0, 255, 0),      # Start position
            3: (255, 0, 0)       # Flag
        }

        for y, row in enumerate(map_obj.boxes):
            for x, box_type in enumerate(row):
                color = colors.get(box_type, (200, 200, 200))
                px = pos_x + x * tile_size
                py = pos_y + y * tile_size
                pygame.draw.rect(self.screen, color, pygame.Rect(px, py, tile_size, tile_size))


    pygame.quit()

        
