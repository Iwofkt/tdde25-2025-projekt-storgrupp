import pygame
import pymunk
import config.settings as settings
from .game_world import GameWorld
from game.utils.renderer import Renderer
from game.utils.input_handler import InputHandler
from game.utils.collision_handler import CollisionHandler
from ..maps import tilemaps as maps
from .menu import Menu
from game.maps.tilemaps import map0, map1, map2, map3, map4, map5, map6, map7
from ..utils.sound_player import SoundPlayer


class Game:
    """Main game application controller.

    Responsible for managing the high-level game state, initializing
    subsystems (renderer, physics space, menu) and routing between menu
    and gameplay loops.
    """

    def __init__(self) -> None:

        # ----- Initialisation ----- #
        pygame.init()

        self.map_list = [map0, map1, map2, map3, map4, map5, map6, map7]
        self.current_map = maps.randomMap()

        # Default game state is menu
        self.current_state = "MENU"

        # -- Initialise the display
        self.screen = pygame.display.set_mode(
            (settings.MENU_WIDTH, settings.MENU_HEIGH),
            flags=(pygame.SCALED | pygame.FULLSCREEN),
        )

        # -- Initialise the physics engine
        self.space = pymunk.Space()
        self.space.gravity = (0.0, 0.0)  # No gravity in top-down view
        self.space.damping = 0.1  # Adds friction to the ground for all objects

        # -- Initialize the game components
        self.game_world = None  # Dependent on map selection when initializing
        self.renderer = None  # Dependent on map selection when initializing

        self.sound_player = SoundPlayer()
        self.input_handler = InputHandler(self.space)

        # -- Initialize the menu components
        self.menu = Menu()

        # -- Initialise the clock
        self.clock = pygame.time.Clock()
        self.skip_update = 0

    # note: text rendering helper moved to `game.utils.helpers.render_text`

    # ----- Main Loop -----#
    def run(self):
        """
        Depending on current game state run different functions and update the
        game clock
        """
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
            self.clock.tick(settings.FRAME_RATE)

        # Clean up pygame when the main loop exits
        pygame.quit()

    def run_menu(self):
        self.input_handler.handle_menu()

        mouse_pos = pygame.mouse.get_pos()
        mouse_pressed = pygame.mouse.get_pressed()

        action = self.menu.detect_main_action(mouse_pos, mouse_pressed)
        if action:
            self.current_state = action

        self.screen.fill((30, 30, 30))
        self.menu.draw_main_menu(self.screen)
        pygame.display.flip()

    def run_settings(self):
        events = pygame.event.get()
        # Let menu inputs process field events first
        self.menu.process_settings_events(events)

        mouse_pos = pygame.mouse.get_pos()
        mouse_pressed = pygame.mouse.get_pressed()

        action = self.menu.detect_settings_action(mouse_pos, mouse_pressed)
        if action == "MENU":
            self.current_state = "MENU"
        elif action == "APPLY":
            shoot_delay_val = self.menu.settings_inputs["SHOOT_DELAY"].get_value()
            tank_max_speed_val = self.menu.settings_inputs["TANK_MAX_SPEED"].get_value()
            max_depth_val = self.menu.settings_inputs["MAX_DEPTH"].get_value()
            ai_difficulty_val = self.menu.settings_inputs["AI_DIFFICULTY"].get_value()

            if shoot_delay_val is not None and shoot_delay_val > 0:
                settings.SHOOT_DELAY = int(shoot_delay_val)
            if max_depth_val is not None and max_depth_val > 0:
                settings.MAX_DEPTH = int(max_depth_val)
            if tank_max_speed_val is not None and tank_max_speed_val > 0:
                settings.TANK_NORMAL_MAX_SPEED = float(tank_max_speed_val)
                settings.TANK_ACCELERATION = settings.TANK_NORMAL_MAX_SPEED * 0.12
            if ai_difficulty_val is not None and ai_difficulty_val > 0:
                settings.AI_DIFFICULTY = float(ai_difficulty_val)

        self.screen.fill((30, 30, 30))
        self.menu.draw_settings(self.screen)
        pygame.display.flip()

    def run_map_selector(self):
        self.input_handler.handle_menu()

        mouse_pos = pygame.mouse.get_pos()
        mouse_pressed = pygame.mouse.get_pressed()

        # get the action the mouse is executing
        action = self.menu.detect_map_action(mouse_pos, mouse_pressed)

        #if the action is to click a map set current map to the chosen map
        # and start the game else set the current state to the action
        # (used to go back to menu)
        if action:
            if action[0] == "GAME":
                self.current_map = self.map_list[action[1]]
                self.current_state = "GAME"
            else:
                self.current_state = action

        self.screen.fill((30, 30, 30))
        self.menu.draw_map_selector(self.screen)

        # Draw map previews
        self.menu.map_preview(self.screen, map0, 180, 100, scale=5.5)
        self.menu.map_preview(self.screen, map1, 380, 100, scale=4.5)
        self.menu.map_preview(self.screen, map2, 170, 206, scale=7)
        self.menu.map_preview(self.screen, map3, 380, 200, scale=4)
        self.menu.map_preview(self.screen, map4, 170, 300, scale=5.5)
        self.menu.map_preview(self.screen, map5, 380, 300, scale=4.5)
        self.menu.map_preview(self.screen, map6, 170, 400, scale=3.35)
        self.menu.map_preview(self.screen, map7, 380, 400, scale=2)

        pygame.display.flip()

    def run_game(self):
        # Initialize game if it hasn't been set up yet
        if not hasattr(self, 'game_world') or self.game_world is None:
            # make the screen fit the current map
            self.screen = pygame.display.set_mode(
                self.current_map.rect().size,
                flags=(pygame.SCALED | pygame.FULLSCREEN),
            )

            self.game_world = GameWorld(self.current_map, self.space, self.sound_player)
            self.renderer = Renderer(self.screen, self.current_map)

            collision_handler = CollisionHandler(self.space, self.game_world, self.sound_player)

        self.input_handler.handle_game(self.game_world)

        # -- Update physics
        self.skip_update = self.game_world.update_physics(self.skip_update)

        # Check collisions and update the objects position
        self.space.step(1 / settings.FRAME_RATE)

        # Post-update and check win condition
        if self.game_world.post_update():
            # Update the score by 1, when win
            if self.game_world.get_player_tank().flag:
                self.game_world.update_scores()
            else:
                self.game_world.reset_score()
            # Reset the map
            self.game_world.reset_map()

            self.current_map = self.game_world.current_map

            self.screen = pygame.display.set_mode(
                self.current_map.rect().size,
                flags=(pygame.SCALED | pygame.FULLSCREEN),
            )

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
            self.game_world.boxes_list,
            self.game_world.tanks_list,
        )
