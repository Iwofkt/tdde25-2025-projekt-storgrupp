# packages
import pygame
import pymunk
from pygame import BLEND_RGB_ADD
import math

from config.settings import TILE_SIZE, FOV, CASTED_RAYS, MAX_DEPTH


class Raycasting():
    """ Raycasting with soft edges using your existing names """

    def __init__(self, current_map, player_tank):
        # store map and player (your existing variables)
        self.current_map = current_map
        self.player_tank = player_tank

        # screen size in pixels (your existing variables)
        self.screen_width, self.screen_height = current_map.rect().size

        # angles and ray constants (your existing variables)
        self.half_fov = FOV / 2
        self.step_angle = FOV / CASTED_RAYS

        # convenience references (your existing variables)
        self.tile_size = TILE_SIZE
        self.map_boxes = current_map.boxes

        # create a surface (your existing setup)
        self.surface = pygame.Surface((self.screen_width, self.screen_height), pygame.SRCALPHA)

        # NEW: create gradient surface for soft edges
        self.gradient_surface = self._create_gradient_surface()

    def _create_gradient_surface(self):
        """Create a radial gradient surface for soft edges (inspired by your CircleLight)"""
        # Use MAX_DEPTH to determine gradient size
        size = MAX_DEPTH * 2
        surf = pygame.Surface((size, size), pygame.SRCALPHA)
        center = (MAX_DEPTH, MAX_DEPTH)

        # Create gradient falloff like your CircleLight
        for y in range(size):
            for x in range(size):
                # Calculate distance from center (like your CircleLight)
                dx = x - center[0]
                dy = y - center[1]
                distance = math.sqrt(dx * dx + dy * dy)

                if distance <= MAX_DEPTH:
                    # Normalized distance (0 at center, 1 at edge) - like your CircleLight
                    normalized_dist = distance / MAX_DEPTH

                    # Smooth falloff - similar to your CircleLight's quadratic falloff
                    # Start fading after 70% distance for smooth edges
                    if normalized_dist > 0.7:
                        falloff = (normalized_dist - 0.7) / 0.3  # 0 to 1 in outer 30%
                        intensity = 1.0 - (falloff ** 1.5)  # Smooth curve like your CircleLight
                        intensity = max(0, intensity)  # Clamp to 0
                    else:
                        intensity = 1.0

                    # Your flashlight color with intensity falloff
                    r = int(30 * intensity)
                    g = int(25 * intensity)
                    b = int(25 * intensity)
                    a = int(255 * intensity)

                    surf.set_at((x, y), (r, g, b, a))

        return surf

    # Your existing raycasting function with soft edges added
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

        # Your existing raycasting loop
        for ray in range(CASTED_RAYS):
            angle = start_angle + ray * self.step_angle
            dx = -math.sin(angle)
            dy = math.cos(angle)

            hit = False
            # step along the ray in pixels (can increase step for perf)
            for depth in range(MAX_DEPTH):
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
                target_x = player_x + dx * MAX_DEPTH
                target_y = player_y + dy * MAX_DEPTH
                light_points.append((target_x, target_y))

        # NEW: Draw with soft edges using your gradient
        self.surface.fill((0, 0, 0, 0))

        if light_points:
            # Method 1: Use gradient mask for smooth edges (recommended)
            self._draw_with_gradient_mask(player_x, player_y, light_points)

            # Method 2: Uncomment below to try the multi-layer approach instead
            # self._draw_with_multiple_layers(player_x, player_y, light_points)

        # Your existing blend operation
        screen.blit(self.surface, (0, 0), special_flags=BLEND_RGB_ADD)

    def _draw_with_gradient_mask(self, player_x, player_y, light_points):
        """Apply gradient to the raycast cone for soft edges"""
        # Create a mask for the exact raycast shape
        mask_surface = pygame.Surface((self.screen_width, self.screen_height), pygame.SRCALPHA)
        mask_surface.fill((0, 0, 0, 0))

        # Draw your original raycast polygon as a mask
        pygame.draw.polygon(mask_surface, (255, 255, 255, 255),
                            [(player_x, player_y)] + light_points)

        # Position gradient at player center
        gradient_pos = (int(player_x - MAX_DEPTH), int(player_y - MAX_DEPTH))

        # Create temporary surface for gradient
        temp_surface = pygame.Surface((self.screen_width, self.screen_height), pygame.SRCALPHA)
        temp_surface.fill((0, 0, 0, 0))
        temp_surface.blit(self.gradient_surface, gradient_pos)

        # Use mask to constrain gradient to raycast shape
        temp_surface.blit(mask_surface, (0, 0), special_flags=pygame.BLEND_RGBA_MULT)

        # Add to main surface
        self.surface.blit(temp_surface, (0, 0))

    def _draw_with_multiple_layers(self, player_x, player_y, light_points):
        """Alternative: Draw multiple expanding layers like your CircleLight concept"""
        # Draw base layer (your original)
        pygame.draw.polygon(self.surface, (30, 25, 25),
                            [(player_x, player_y)] + light_points)

        # Add soft edges with expanding layers (inspired by gradient concept)
        layers = [
            (1.02, 180),  # Slightly larger, medium alpha
            (1.05, 120),  # Larger, lower alpha
            (1.08, 80),  # Even larger, even lower alpha
            (1.12, 40),  # Larger still, very low alpha
            (1.15, 20)  # Largest, almost transparent
        ]

        for expansion, alpha in layers:
            # Expand points outward
            expanded_points = []
            for point in light_points:
                vec_x = point[0] - player_x
                vec_y = point[1] - player_y
                expanded_x = player_x + vec_x * expansion
                expanded_y = player_y + vec_y * expansion
                expanded_points.append((expanded_x, expanded_y))

            # Draw expanded layer with lower alpha
            color_with_alpha = (30, 25, 25, alpha)
            temp_layer = pygame.Surface((self.screen_width, self.screen_height), pygame.SRCALPHA)
            pygame.draw.polygon(temp_layer, color_with_alpha,
                                [(player_x, player_y)] + expanded_points)
            self.surface.blit(temp_layer, (0, 0))