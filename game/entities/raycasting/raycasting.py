import pygame
from pygame import BLEND_RGB_ADD
import config.settings as settings
import math
import pymunk


class Raycasting():
    """ Implements raycasting fog of war with proper collision detection """

    def __init__(self, current_map, player_tank, space):
        # store map and player
        self.current_map = current_map
        self.player_tank = player_tank
        self.space = space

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

        # Create a pymunk body and add it to space FIRST
        self.body = pymunk.Body(body_type=pymunk.Body.KINEMATIC)
        self.body.position = player_tank.body.position
        self.body.angle = player_tank.body.angle  # Set initial angle
        self.space.add(self.body)

        # We'll create the shape dynamically in update_screen
        self.shape = None

        # Store owner for collision filtering
        self.owner = player_tank

    def create_cone_shape(self, light_points, player_tile_x, player_tile_y):
        """Create a polygon shape that matches the light cone"""

        # Remove old shape if it exists
        if self.shape and self.shape in self.space.shapes:
            self.space.remove(self.shape)
            self.shape = None

        if not light_points or len(light_points) < 2:
            return

        # Get current body angle
        current_angle = self.body.angle

        # Convert light points from pixels to tile coordinates, relative to player
        relative_points = []
        for px, py in light_points:
            # Convert from pixels to tile coordinates
            tx = px / self.tile_size
            ty = py / self.tile_size

            # Make relative to player position
            dx = tx - player_tile_x
            dy = ty - player_tile_y

            # Rotate the point by -current_angle to convert to body-local coordinates
            # This accounts for the body's current rotation
            cos_angle = math.cos(-current_angle)
            sin_angle = math.sin(-current_angle)
            rel_x = dx * cos_angle - dy * sin_angle
            rel_y = dx * sin_angle + dy * cos_angle

            relative_points.append((rel_x, rel_y))

        # We need at least 3 points for a polygon (player position + 2 light points)
        # The polygon vertices should be: player position (0,0) + all light points
        vertices = [(0, 0)]  # Player position at origin

        # Add the light points to create the cone
        vertices.extend(relative_points)

        # Try to create the polygon
        try:
            # Create the polygon shape
            self.shape = pymunk.Poly(self.body, vertices)
            self.shape.sensor = True  # Make it a sensor
            self.shape.collision_type = settings.COLLISION_TYPE["raycast"]
            self.shape.data = {"owner": self.owner}  # Store owner reference

            # Add to space - body is already in space
            self.space.add(self.shape)

            # Debug
            # print(f"Created cone shape with {len(vertices)} vertices, angle: {math.degrees(current_angle)}°")

        except Exception as e:
            print(f"Failed to create cone shape: {e}")
            # Fallback to a pre-rotated triangle
            self.create_fallback_shape()

    def create_fallback_shape(self):
        """Create a simple triangle shape as fallback"""
        # Remove old shape if exists
        if self.shape and self.shape in self.space.shapes:
            self.space.remove(self.shape)

        # Create a triangle that approximates the cone
        # Calculate based on FOV and MAX_DEPTH
        max_depth_tiles = settings.MAX_DEPTH / self.tile_size
        half_width = math.tan(self.half_fov) * max_depth_tiles

        # The triangle points forward (along body's local +Y axis)
        vertices = [
            (0, 0),  # Tip at player position
            (-half_width, max_depth_tiles),  # Left corner
            (half_width, max_depth_tiles)  # Right corner
        ]

        try:
            self.shape = pymunk.Poly(self.body, vertices)
            self.shape.sensor = True
            self.shape.collision_type = settings.COLLISION_TYPE["raycast"]
            self.shape.data = {"owner": self.owner}
            self.space.add(self.shape)
            # print(f"Created fallback triangle shape")
        except Exception as e:
            print(f"Failed to create fallback shape: {e}")
            # Last resort: create a small circle
            self.shape = pymunk.Circle(self.body, radius=max_depth_tiles / 4)
            self.shape.sensor = True
            self.shape.collision_type = settings.COLLISION_TYPE["raycast"]
            self.shape.data = {"owner": self.owner}
            self.space.add(self.shape)
            print(f"Created circle shape as last resort")

    # raycasting light and shadow system
    def update_screen(self, screen):
        current_pos = self.player_tank.body.position
        player_tile_x = current_pos.x
        player_tile_y = current_pos.y

        # convert physics (tile) coords to pixel coords for rendering/raycasting
        player_x = player_tile_x * self.tile_size
        player_y = player_tile_y * self.tile_size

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

        # Update the body position and angle to follow the player
        self.body.position = current_pos
        self.body.angle = self.player_tank.body.angle

        # Create/update the cone collision shape
        self.create_cone_shape(light_points, player_tile_x, player_tile_y)

        # draw light cone polygon (player position already in pixels)
        if light_points:
            self.surface.fill((0, 0, 0, 0))
            pygame.draw.polygon(self.surface, (30, 25, 25), [(player_x, player_y)] + light_points)

        # blend it onto the screen
        screen.blit(self.surface, (0, 0), special_flags=BLEND_RGB_ADD)

        # Optional: draw the collision shape outline for debugging
        if False:  # Set to True to enable debug drawing
            if self.shape and hasattr(self.shape, 'get_vertices'):
                try:
                    # Get vertices in world coordinates
                    vertices_world = []
                    for v in self.shape.get_vertices():
                        # Convert from body-local to world coordinates
                        world_v = v.rotated(self.body.angle) + self.body.position
                        # Convert to pixel coordinates for drawing
                        pixel_v = (world_v.x * self.tile_size, world_v.y * self.tile_size)
                        vertices_world.append(pixel_v)

                    # Draw the collision polygon outline
                    if len(vertices_world) >= 3:
                        pygame.draw.polygon(screen, (255, 0, 0), vertices_world, 1)
                except Exception as e:
                    # print(f"Error drawing collision shape: {e}")
                    pass

    def cleanup(self):
        """Clean up physics objects when done"""
        if self.shape and self.shape in self.space.shapes:
            self.space.remove(self.shape)
        if self.body and self.body in self.space.bodies:
            self.space.remove(self.body)