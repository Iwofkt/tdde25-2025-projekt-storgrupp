import pygame
import pymunk
from config.settings import FRAME_RATE
from .game_world import GameWorld
from .renderer import Renderer
from .input_handler import InputHandler
from ..maps import tilemaps as maps


class Game:
    def __init__(self):

        # ----- Initialisation ----- #

        # -- Initialise the display
        pygame.init()
        self.current_map = maps.randomMap()
        self.screen = pygame.display.set_mode(self.current_map.rect().size)

        # -- Initialise the physics engine
        self.space = pymunk.Space()
        self.space.gravity = (0.0, 0.0)  # No gravity in top-down view
        self.space.damping = 0.1  # Adds friction to the ground for all objects

        # -- Initialize the components
        self.game_world = GameWorld(self.current_map, self.space)
        self.renderer = Renderer(self.screen, self.current_map)
        self.input_handler = InputHandler(self.space, self.game_world)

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
                # Update the score by 1, when win
                self.game_world.text_list[0].update_score(1)
                self.game_world.text_list[1].update_score(1)
                # Reset the map inside the game world (creates new map,
                # objects and lights). After that we must update the
                # Game-level references (current_map, screen, renderer)
                # so the display adapts to the new map size.
                self.game_world.reset_map()

                # Sync the Game's current_map with the GameWorld
                self.current_map = self.game_world.current_map

                # Recreate the display surface to match the new map size
                self.screen = pygame.display.set_mode(self.current_map.rect().size)

                # Recreate the renderer so the background is regenerated
                # with the new screen size and map
                self.renderer = Renderer(self.screen, self.current_map)

            # -- Update Display
            self.renderer.render(
                self.game_world.game_objects_list,
                self.game_world.lights_list,
                self.game_world.text_list,
                self.game_world.particles_list,
                self.game_world.boxes_list
            )

            # Control the game frame rate
            self.clock.tick(FRAME_RATE)

        pygame.quit()
