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

        self.buttons = [
            "Play (Survival)", 20, 20, 50, 50, "GAME"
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
        # -- Handle the events (now dependent on eventhandler running)
        while self.input_handler.running:
            if self.current_state == "MENU":
                self.run_menu()
            elif self.current_state == "GAME":
                self.run_game()

            # Control the game frame rate
            self.clock.tick(FRAME_RATE)
            
    def run_menu(self):
        #import pyrfc3339 from gooners # ska vi ta bort simon??
        
        self.screen.fill((30, 30, 30))
        for btn in self.buttons:
            btn.draw(self.screen, font, mouse_pos)

        pygame.display.flip()

    def run_game(self):
        player_tank = self.game_world.get_player_tank()
        self.input_handler.handle_events(player_tank)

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

        
