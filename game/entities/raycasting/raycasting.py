# packages
import pygame
from config.settings import TILE_SIZE, FOV, CASTED_RAYS, MAX_DEPTH
import math

class Raycasting():
    """ Implements raycasting fog of war """

    def __init__(self, current_map, player_tank):
        # global constants
        self.screen_width = current_map.height
        self.screen_height = current_map.width

        self.MAP_SIZE = 8

        self.half_fov = FOV / 2
        self.step_angle = FOV / CASTED_RAYS

        self.current_pos = player_tank.body.position
        self.player_x = self.current_pos.x
        self.player_y = self.current_pos.y
        
        self.start_angle = player_tank.body.angle - self.half_fov

        self.light_points = []
        
        self.map_len = current_map.boxes

    # raycasting light and shadow system
    def cast_light(self, screen):
        for ray in range(CASTED_RAYS):
            for depth in range(MAX_DEPTH):
                target_x = self.player_x - math.sin(self.start_angle) * depth
                target_y = self.player_y + math.cos(self.start_angle) * depth

                for rows in self.map_len:
                    for boxes in rows:
                        if boxes == 1:
                            self.light_points.append((target_x, target_y))
                            break

            else:
                # if no wall hit, use max distance point
                target_x = self.player_x - math.sin(self.start_angle) * MAX_DEPTH
                target_y = self.player_y + math.cos(self.start_angle) * MAX_DEPTH
                self.light_points.append((target_x, target_y))

            self.start_angle += self.step_angle

        # create a dark overlay
        shadow_surface = pygame.Surface((self.screen_width, self.screen_height), pygame.SRCALPHA)
        shadow_surface.fill((0, 0, 0, 230))  # mostly dark

        # draw light cone polygon
        pygame.draw.polygon(shadow_surface, (0, 0, 0, 0), [(self.player_x, self.player_y)] + self.light_points)

        # blend it onto the screen
        screen.blit(shadow_surface, (0, 0))