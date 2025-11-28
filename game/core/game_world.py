import math
import random

import config.settings as settings
from game.entities import light_object, rectangle_light, circle_light, box, base, score, game_object, tank, highscore, flag, static_barrier, particles, raycasting
from ..utils import image_loader
from pygame import BLEND_RGB_ADD, BLEND_RGB_SUB
from game.maps.map import Map
from pymunk import Space
from game.maps import tilemaps
from game.utils.ai import Ai


class GameWorld:
    def __init__(self, current_map: Map, space: Space):
        self.space: Space = space
        self.current_map: Map = current_map
        self.game_objects_list: list[game_object.GameObject] = []
        self.tanks_list: list[tank.Tank] = []
        self.lights_list: list[light_object.Light | raycasting.Raycasting] = []
        self.text_list = []
        self.particles_list = []
        self.boxes_list = []
        self.static_barriers_list = []
        self.ai_list = []

        self.flag_inst = None
        self.raycasting = None
        self.create_world()

    def create_world(self):
        # -- Create the boxes
        self.create_boxes()

        # -- Create the tanks
        self.create_tanks()

        # -- Create the flag
        self.create_flag()

        # Create flag light
        self.create_light()

        # -- Create the bases
        self.create_base()

        # -- Create the static barriers
        self.create_static_barriers()

        # -- Create text instance
        self.create_text()

        # Add darkness to the whole map
        self.create_darkness()

        #Create dust:
        self.create_dust()

        #Create raycasting for the player
        self.raycasting = raycasting.Raycasting(self.current_map, self.get_player_tank())
        self.lights_list.append(self.raycasting)

    ### FUNCTIONS OUTSIDE CREATE WORLD LOOP ###

    # Cretate boxes function
    def create_boxes(self):
        for x in range(0, self.current_map.width):
            for y in range(0, self.current_map.height):
                # Get the type of boxes
                box_type = self.current_map.boxAt(x, y)
                # If the box type is not 0 (aka grass tile), create a box
                if box_type != 0:
                    # Create a "Box" using the box type, as well as the x,y
                    # coordinates, and the pymunk space
                    box_inst = box.get_box_with_type(
                        x, y, box_type, self.space
                        )

                    self.boxes_list.append(box_inst)


    # Cretate tanks function
    def create_tanks(self):
        # Loop over the starting position
        for i in range(0, len(self.current_map.start_positions)):
            # Get the starting position of the tank "i"
            pos = self.current_map.start_positions[i]

            # Create the tank
            tank_inst = tank.Tank(
                pos[0], pos[1], pos[2],
                image_loader.get_tanks()[i], self.space)

            # Add the tank to the list of tanks
            self.tanks_list.append(tank_inst)
            self.game_objects_list.append(tank_inst)

            if not i == 0:
                ai_inst = Ai(
                    tank_inst,
                    self.game_objects_list,
                    self.tanks_list, self.space,
                    self.current_map,
                    self.boxes_list
                )
                self.ai_list.append(ai_inst)
                tank_inst.ai = ai_inst
                tank_inst.TANK_ACCELERATION *= settings.AI_DIFFICULTY
                tank_inst.max_speed *= settings.AI_DIFFICULTY
                tank_inst.bullet_speed *= settings.AI_DIFFICULTY


    # Create flag function
    def create_flag(self):
        self.flag_inst = flag.Flag(
            self.current_map.flag_position[0],
            self.current_map.flag_position[1]
        )
        self.game_objects_list.append(self.flag_inst)


    # Create light function
    def create_light(self):
        flag_light = circle_light.CircleLight(
            (self.flag_inst.x, self.flag_inst.y),
            (70, 25, 25), 55, BLEND_RGB_ADD)
        self.lights_list.append(flag_light)
        self.flag_inst.follow = flag_light


    # Create base function
    def create_base(self):
        for i in range(0, len(self.current_map.start_positions)):
            pos = self.current_map.start_positions[i]
            base_inst = base.Base(pos[0], pos[1], image_loader.get_bases()[i])
            self.game_objects_list.append(base_inst)

            # Create base light
            base_light = circle_light.CircleLight(pos, (45, 45, 45), 85, BLEND_RGB_ADD)
            self.lights_list.append(base_light)


    # Create boundaries function
    def create_static_barriers(self):
        # left barrier
        self.static_barriers_list.append(static_barrier.StaticBarrier(0, 0, 0, self.current_map.height, self.space))
        # right barrier
        self.static_barriers_list.append(static_barrier.StaticBarrier(
            self.current_map.width, 0,
            self.current_map.width, self.current_map.height, self.space
        ))
        # top barrier
        self.static_barriers_list.append(static_barrier.StaticBarrier(0, 0, self.current_map.width, 0, self.space))
        # bottom barrier
        self.static_barriers_list.append(static_barrier.StaticBarrier(
            0, self.current_map.height,
            self.current_map.width, self.current_map.height, self.space
        ))

    # Create text instance function
    def create_text(self):
        self.text_list.append(score.Score())
        self.text_list.append(highscore.Highscore())


    # Add darkness function
    def create_darkness(self):
        darkness = rectangle_light.RectangleLight(
            (0, 0), (70, 70, 70), self.current_map.rect().size, BLEND_RGB_SUB
        )
        self.lights_list.append(darkness)


    # Create dust function
    def create_dust(self):
        for i in range(self.current_map.width*self.current_map.height*5):
            color = random.randint(10, 35)
            particle_inst = particles.Particle(
                self.space,
                (
                    color,
                    color,
                    color,
                    random.randint(1, 100)),
                1,
                (0, 0),
                0,
                (self.current_map.width, self.current_map.height))
            particle_inst.rand_velocity()
            self.particles_list.append(particle_inst)


    def reset_map(self):
        # Reset all boxes
        for obj in self.boxes_list:
                self.space.remove(obj.shape, obj.body)
        self.boxes_list = []

        # Reset all players
        for obj in self.tanks_list:
                self.space.remove(obj.shape, obj.body)
        self.tanks_list: list[tank.Tank] = []

        # Reset all particles
        for part in self.particles_list:
                self.space.remove(part.shape, part.body)
        self.particles_list = []

        self.game_objects_list: list[game_object.GameObject] = []
        self.lights_list: list[light_object.Light] = []

        for barrier in self.static_barriers_list:
            self.space.remove(barrier.shape)
        self.static_barriers_list = []
        

        self.current_map = tilemaps.randomMap()

        # Reset flag
        self.create_flag()

        # Reset tanks
        self.create_tanks()

        # Reset map
        self.create_boxes()
        self.create_base()
        self.create_static_barriers()

        # Reset darkness, light
        self.create_darkness()
        self.create_dust()
        self.create_light()

        self.raycasting = raycasting.Raycasting(self.current_map, self.get_player_tank())
        self.lights_list.append(self.raycasting)


    # -- Update physics
    def update_physics(self, skip_update):
        if skip_update == 0:
            # Loop over all the game objects and update their speed in function
            # of their acceleration.
            for obj in self.game_objects_list:
                obj.update()

                self.update_particles(1 / 60)

            return 2
        else:
            return skip_update - 1

    # Update object that depends on another object position
    # (for instance a flag)
    def post_update(self):
        for obj in self.game_objects_list:
            obj.post_update()
        
        if self.get_player_tank().has_won():
            return True  # Win condition met for player tank

        for tank_inst in self.tanks_list:
            # Grab the flag if possible
            tank_inst.try_grab_flag(self.flag_inst)
            # Check for win condition
        
        return False

    def get_player_tank(self):
        return self.tanks_list[0] if self.tanks_list else None

    def update_particles(self, dt):
        dead_particles = []

        for p in self.particles_list:
            if p.update(dt):  # particle requests destruction
                dead_particles.append(p)

        # remove dead ones
        for p in dead_particles:
            self.space.remove(p.shape, p.body)
            self.particles_list.remove(p)

    def obj_hit(self, body, color, radius = (1, 1), amount = 5, time = 3):
        for i in range(amount):
            particle_inst = particles.Particle(
                self.space,
                (random.randint(color[0][0], color[0][1]), random.randint(color[1][0], color[1][1]), random.randint(color[2][0], color[2][1]), random.randint(110, 250)),
                random.randint(radius[0], radius[1]),
                body.body.position,
                velocity=(-body.body.angle + random.uniform(-math.pi, math.pi), 4),
                life_time= time
            )
            self.particles_list.append(particle_inst)

