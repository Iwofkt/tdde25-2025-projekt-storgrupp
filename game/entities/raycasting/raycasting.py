import pygame
from pygame import BLEND_RGB_ADD

import config.settings as settings
#from config.settings import TILE_SIZE, FOV, CASTED_RAYS, MAX_DEPTH
import math

class Raycasting():
    """ Implements raycasting fog of war """

    def __init__(self, current_map, player_tank):
        # store map and player
        self.current_map = current_map
        self.player_tank = player_tank

        # screen size in pixels
        self.screen_width, self.screen_height = current_map.rect().size

        # angles and ray constants
        self.half_fov = settings.FOV / 2
        self.step_angle = settings.FOV / settings.CASTED_RAYS

        # convenience references
        self.tile_size = settings.TILE_SIZE
        self.map_boxes = current_map.boxes

        # create a surface
        self.surface = pygame.Surface((self.screen_width, self.screen_height), pygame.SRCALPHA)

    # raycasting light and shadow system
    def update_screen(self, screen):
        current_pos = self.player_tank.body.position
        # convert physics (tile) coords to pixel coords for rendering/raycasting
        player_x = current_pos.x * self.tile_size
        player_y = current_pos.y * self.tile_size

        light_points = []

        # body.angle is already in radians
        start_angle = self.player_tank.body.angle - self.half_fov

        map_w = self.current_map.width
        map_h = self.current_map.height

        for ray in range(settings.CASTED_RAYS):
            angle = start_angle + ray * self.step_angle
            dx = -math.sin(angle)
            dy = math.cos(angle)

            hit = False
            # step along the ray in pixels (can increase step for perf)
            for depth in range(settings.MAX_DEPTH):
                target_x = player_x + dx * depth
                target_y = player_y + dy * depth

                col = int(target_x / self.tile_size)
                row = int(target_y / self.tile_size)

                # check bounds and tile collision
                if 0 <= col < map_w and 0 <= row < map_h:
                    if self.current_map.boxAt(col, row) == 1:
                        light_points.append((target_x, target_y))
                        hit = True
                        break
                else:
                    # outside map: use this point
                    light_points.append((target_x, target_y))
                    hit = True
                    break

            if not hit:
                # no hit: use max distance point
                target_x = player_x + dx * settings.MAX_DEPTH
                target_y = player_y + dy * settings.MAX_DEPTH
                light_points.append((target_x, target_y))


        # draw light cone polygon (player position already in pixels)
        if light_points:
            self.surface.fill((0,0,0,0))
            pygame.draw.polygon(self.surface, (30, 25, 25), [(player_x, player_y)] + light_points)

        # blend it onto the screen
        screen.blit(self.surface, (0, 0), special_flags=BLEND_RGB_ADD)

        self.shape.collision_type = settings.COLLISION_TYPE["player"]