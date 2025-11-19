import pygame
import pymunk
from config.settings import FRAME_RATE
from .game_world import GameWorld
from .renderer import Renderer
from .input_handler import InputHandler
from .collision_handler import CollisionHandler
from ..maps import tilemaps as maps
from game.entities.text_objects import button


class Game:
    def __init__(self):

        # ----- Initialisation ----- #

        # -- Initialise the display
        pygame.init()
        self.current_state = "MENU"

        self.current_map = maps.randomMap()
        self.screen = pygame.display.set_mode(self.current_map.rect().size)

        self.MENU_WIDTH, self.MENU_HEIGHT = 500, 450
        self.menu_screen = pygame.display.set_mode((self.MENU_WIDTH, self.MENU_HEIGHT))
        self.font = pygame.font.SysFont(None, 36)

        # -- Initialise the buttons
        self.menu_buttons = [
            button.Button("Play", 187, 150, 126, 50, "GAME"),
            button.Button("Map Selector", 150, 230, 200, 50, "MAP_SELECTOR"),
            button.Button("Settings", 170, 310, 160, 50, "SETTINGS")
        ]
        
        # -- Initialise the physics engine
        self.space = pymunk.Space()
        self.space.gravity = (0.0, 0.0)  # No gravity in top-down view
        self.space.damping = 0.1  # Adds friction to the ground for all objects

        # -- Initialize the components
        self.game_world = GameWorld(self.current_map, self.space)
        self.renderer = Renderer(self.screen, self.current_map)
        self.input_handler = InputHandler(self.space, self.game_world)
        self.collision_handler = CollisionHandler(self.space, self.game_world)

        # -- Initialise the clock
        self.clock = pygame.time.Clock()
        self.skip_update = 0

    # ----- Main Loop -----#

    def run(self):
        while self.input_handler.running:
            if self.current_state == "MENU":
                self.run_menu()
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
                self.current_state = btn.action
        
        self.menu_screen.fill((30, 30, 30))
        for btn in self.menu_buttons:
            btn.draw(self.menu_screen, self.font, mouse_pos)

        pygame.display.flip()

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

        # -- Update Display
        self.renderer.render(
            self.game_world.game_objects_list,
            self.game_world.lights_list,
            self.game_world.text_list,
            self.game_world.particles_list,
            self.game_world.boxes_list
        )

    pygame.quit()

        
