import pygame
import pymunk
import config.settings as settings
from .game_world import GameWorld
from game.utils.renderer import Renderer
from game.utils.input_handler import InputHandler
from game.utils.collision_handler import CollisionHandler
from ..maps import tilemaps as maps
from game.entities.text_objects import button
from game.entities.text_objects import input_field
from game.maps.tilemaps import map0, map1, map2, map3, map4, map5, map6, map7


class Game:
    def __init__(self):

        # ----- Initialisation ----- #

        # -- Initialise the display
        self.map_list = [map0, map1, map2, map3, map4, map5, map6, map7]
        self.current_map = None
        pygame.init()
        self.current_state = "MENU"

        self.MENU_WIDTH, self.MENU_HEIGHT = 500, 450
        self.screen = pygame.display.set_mode((self.MENU_WIDTH, self.MENU_HEIGHT), flags=pygame.SCALED|pygame.FULLSCREEN)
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
            "SHOOT_DELAY": input_field.InputField(260, 120, 150, 40, text=str(settings.SHOOT_DELAY), placeholder="Delay"),
            "TANK_MAX_SPEED": input_field.InputField(260, 180, 150, 40, text=str(settings.TANK_NORMAL_MAX_SPEED), placeholder="Max Speed"),
            "MAX_DEPTH": input_field.InputField(260, 240, 150, 40, text=str(settings.MAX_DEPTH), placeholder="Depth"),
            "AI_DIFFICULTY": input_field.InputField(260, 300, 150, 40, text=str(settings.AI_DIFFICULTY), placeholder="AI Difficulty")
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
            self.clock.tick(settings.FRAME_RATE)
            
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
        events = pygame.event.get()
        for event in events:
            self.input_handler.handle_menu()
            for field in self.settings_inputs.values():
                field.handle_event(event)

        mouse_pos = pygame.mouse.get_pos()
        mouse_pressed = pygame.mouse.get_pressed()

        for btn in self.settings_buttons:
            if btn.is_clicked(mouse_pos, mouse_pressed):
                if btn.action == "MENU":
                    self.current_state = "MENU"
                elif btn.action == "APPLY":
                    shoot_delay_val = self.settings_inputs["SHOOT_DELAY"].get_value()
                    tank_max_speed_val = self.settings_inputs["TANK_MAX_SPEED"].get_value()
                    max_depth_val = self.settings_inputs["MAX_DEPTH"].get_value()
                    ai_difficulty_val = self.settings_inputs["AI_DIFFICULTY"].get_value()

                    if shoot_delay_val is not None and shoot_delay_val > 0:
                        settings.SHOOT_DELAY = int(shoot_delay_val)
                    if max_depth_val is not None and max_depth_val > 0:
                        settings.MAX_DEPTH = int(max_depth_val)
                    if tank_max_speed_val is not None and tank_max_speed_val > 0:
                        settings.TANK_NORMAL_MAX_SPEED = float(tank_max_speed_val)
                        settings.TANK_ACCELERATION = settings.TANK_NORMAL_MAX_SPEED * 0.12
                    if ai_difficulty_val is not None and ai_difficulty_val > 0:
                        settings.AI_DIFFICULTY = float(ai_difficulty_val)

                    if hasattr(self, "game_world") and self.game_world is not None:
                        for t in self.game_world.tanks_list:
                            if t is None:
                                continue
                            if getattr(t, "ai", None) is None:
                                t.max_speed = settings.TANK_NORMAL_MAX_SPEED
                                t.TANK_ACCELERATION = settings.TANK_ACCELERATION
                            else:
                                t.max_speed = settings.TANK_NORMAL_MAX_SPEED * settings.AI_DIFFICULTY
                                t.TANK_ACCELERATION = settings.TANK_ACCELERATION * settings.AI_DIFFICULTY

        self.screen.fill((30, 30, 30))

        title_font = pygame.font.SysFont(None, 42)
        title_surface = title_font.render("Settings", True, (255, 255, 255))
        self.screen.blit(title_surface, (190, 40))

        # Labels för fälten
        label_font = pygame.font.SysFont(None, 28)
        sd_label = label_font.render("Shoot Delay:", True, (255, 255, 255))
        tms_label = label_font.render("Tank Max Speed:", True, (255, 255, 255))
        md_label = label_font.render("Max Depth:", True, (255, 255, 255))
        ad_label = label_font.render("AI Difficulty:", True, (255, 255, 255))
        self.screen.blit(sd_label, (60, 130))
        self.screen.blit(tms_label, (60, 190))
        self.screen.blit(md_label, (60, 250))
        self.screen.blit(ad_label, (60, 310))

        # Rita input-fälten
        self.settings_inputs["SHOOT_DELAY"].draw(self.screen, self.font)
        self.settings_inputs["TANK_MAX_SPEED"].draw(self.screen, self.font)
        self.settings_inputs["MAX_DEPTH"].draw(self.screen, self.font)
        self.settings_inputs["AI_DIFFICULTY"].draw(self.screen, self.font)
        
        # Rita knapparna
        for btn in self.settings_buttons:
            btn.draw(self.screen, self.font, mouse_pos)

        pygame.display.flip()

    def run_map_selector(self):
        self.input_handler.handle_menu()

        mouse_pos = pygame.mouse.get_pos()
        mouse_pressed = pygame.mouse.get_pressed()

        for btn in self.map_selector_buttons:

            if btn.is_clicked(mouse_pos, mouse_pressed):
                if btn.action[0] == "GAME":
                    self.current_map =  self.map_list[btn.action[1]]
                    self.start_game()
                else:
                    self.current_state = btn.action
        
        self.screen.fill((30, 30, 30))
        for btn in self.map_selector_buttons:
            btn.draw(self.screen, self.font, mouse_pos)

        title_font = pygame.font.SysFont(None, 42)
        title_surface = title_font.render("Map Selector", True, (255, 125, 125))
        self.screen.blit(title_surface, (130, 40))

        self.map_preview(map0, 180, 90, scale = 5.5)
        self.map_preview(map1, 380, 90, scale = 4.5)
        self.map_preview(map2, 170, 195, scale = 7)
        self.map_preview(map3, 380, 190, scale = 4)
        self.map_preview(map4, 170, 290, scale = 5.5)
        self.map_preview(map5, 380, 290, scale = 4.5)
        self.map_preview(map6, 170, 390, scale = 3.35)
        self.map_preview(map7, 380, 390, scale = 2)

        pygame.display.flip()

    def start_game(self):
        if not self.current_map:
            self.current_map = maps.randomMap()

        self.screen = pygame.display.set_mode(self.current_map.rect().size, flags=pygame.SCALED|pygame.FULLSCREEN)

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
        self.space.step(1 / settings.FRAME_RATE)

        # Post-update and check win condition
        if self.game_world.post_update():
            # Update the score by 1, when win
            if self.game_world.get_player_tank().flag:
                self.game_world.text_list[0].update_score(1)
                self.game_world.text_list[1].update_score(1)
            else:
                self.game_world.text_list[0].reset_score()
            # Reset the map
            self.game_world.reset_map()

            self.current_map = self.game_world.current_map

            self.screen = pygame.display.set_mode(self.current_map.rect().size, flags=pygame.SCALED|pygame.FULLSCREEN)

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
            self.game_world.tanks_list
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
                pygame.draw.rect(
                    self.screen,
                    color,
                    pygame.Rect(pos_x + x * tile_size, pos_y + y * tile_size, tile_size, tile_size)
                )

    pygame.quit()

        
