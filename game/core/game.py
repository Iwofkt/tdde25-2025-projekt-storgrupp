import pygame
import pymunk
import pymunk.pygame_util
from config.settings import FRAME_RATE
from .game_world import GameWorld
from .renderer import Renderer
from .input_handler import InputHandler
from ..maps import tilemaps as maps
from ..entities.lights import rectangle_light
from pygame import BLEND_RGB_SUB


class Game:
    def __init__(self):

        # ----- Initialisation ----- #

        # -- Initialise the display
        pygame.init()
        self.current_map = maps.map6
        self.screen = pygame.display.set_mode(self.current_map.rect().size)

        # -- Initialise the physics engine
        self.space = pymunk.Space()
        self.space.gravity = (0.0, 0.0)
        self.space.damping = 0.1 # Adds friction to the ground for all objects

        # -- Initialize the components
        self.game_world = GameWorld(self.current_map, self.space)
        self.renderer = Renderer(self.screen, self.current_map)
        self.input_handler = InputHandler(self.space, self.game_world)

        # Add darkness to the whole map
        darkness = rectangle_light.RectangleLight(
            (0, 0), (50, 50, 50), self.current_map.rect().size, BLEND_RGB_SUB
        )
        self.game_world.lights_list.append(darkness)

        # -- Initialise the clock
        self.clock = pygame.time.Clock()
        self.skip_update = 0

    # ----- Main Loop -----#

    def run(self):
        # -- Handle the events (now dependent on eventhandler running)
        while self.input_handler.running:
            player_tank = self.game_world.get_player_tank()
            self.input_handler.handle_events(player_tank)

            # -- Update physics
            self.skip_update = self.game_world.update_physics(self.skip_update)

            # Check collisions and update the objects position
            self.space.step(1 / FRAME_RATE)

            # Post-update and check win condition
            if self.game_world.post_update():
                print("Tank has won!")
                break

            # -- Update Display
            self.renderer.render(
                self.game_world.game_objects_list,
                self.game_world.lights_list
            )

            # Control the game frame rate
            self.clock.tick(FRAME_RATE)

        pygame.quit()