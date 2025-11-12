import random

from game.entities import light_object, rectangle_light, circle_light, box, base, score, game_object, tank, highscore, flag, static_barrier, particles
from ..utils import image_loader
from pygame import BLEND_RGB_ADD, BLEND_RGB_SUB
from game.maps.map import Map
from pymunk import Space


class GameWorld:
    def __init__(self, current_map: Map, space: Space):
        self.space: Space = space
        self.current_map: Map = current_map
        self.game_objects_list: list[game_object.GameObject] = []
        self.tanks_list: list[tank.Tank] = []
        self.lights_list: list[light_object.Light] = []
        self.text_list = []
        self.particles_list = []

        self.flag_inst = None
        self.create_world()

    def create_world(self):
        # -- Create the boxes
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

                    self.game_objects_list.append(box_inst)

        # -- Create the tanks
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

        # -- Create the flag
        self.flag_inst = flag.Flag(
            self.current_map.flag_position[0],
            self.current_map.flag_position[1]
        )
        self.game_objects_list.append(self.flag_inst)

        # Create flag light
        flag_light = circle_light.CircleLight(
            (self.flag_inst.x, self.flag_inst.y),
            (50, 15, 15), 50, BLEND_RGB_ADD)
        self.lights_list.append(flag_light)
        self.flag_inst.follow = flag_light

        # -- Create the bases
        for i in range(0, len(self.current_map.start_positions)):
            pos = self.current_map.start_positions[i]
            base_inst = base.Base(pos[0], pos[1], image_loader.get_bases()[i])
            self.game_objects_list.append(base_inst)

            # Create base light
            base_light = circle_light.CircleLight(pos, (25, 25, 25), 75, BLEND_RGB_ADD)
            self.lights_list.append(base_light)

        # -- Create the static barriers
        self.create_static_barriers()

        # -- Create text instance
        self.text_list.append(score.Score())
        self.text_list.append(highscore.Highscore())

        # Add darkness to the whole map
        darkness = rectangle_light.RectangleLight(
            (0, 0), (50, 50, 50), self.current_map.rect().size, BLEND_RGB_SUB
        )
        self.lights_list.append(darkness)

        #Create dust:
        self.create_dust()

    def create_static_barriers(self):
        # left barrier
        static_barrier.StaticBarrier(0, 0, 0, self.current_map.height, self.space)
        # right barrier
        static_barrier.StaticBarrier(
            self.current_map.width, 0,
            self.current_map.width, self.current_map.height, self.space
        )
        # top barrier
        static_barrier.StaticBarrier(0, 0, self.current_map.width, 0, self.space)
        # bottom barrier
        static_barrier.StaticBarrier(
            0, self.current_map.height,
            self.current_map.width, self.current_map.height, self.space
        )

    # -- Update physics
    def update_physics(self, skip_update):
        if skip_update == 0:
            # Loop over all the game objects and update their speed in function
            # of their acceleration.
            for obj in self.game_objects_list:
                obj.update()
            return 2
        else:
            return skip_update - 1

    # Update object that depends on another object position
    # (for instance a flag)
    def post_update(self):
        for obj in self.game_objects_list:
            obj.post_update()

        for tank_inst in self.tanks_list:
            # Grab the flag if possible
            tank_inst.try_grab_flag(self.flag_inst)
            # Check for win condition
            if tank_inst.has_won():
                return True  # Win condition met
        return False

    def get_player_tank(self):
        return self.tanks_list[0] if self.tanks_list else None

    def reset_map(self):
        # Reset flag
        self.get_player_tank().flag = None
        self.flag_inst.is_on_tank = False
        self.flag_inst.x, self.flag_inst.y = self.current_map.flag_position
        self.flag_inst.orientation = 0

        # Reset tanks
        for tank_inst in self.tanks_list:
            tank_inst.reset()

    def create_dust(self):
        for i in range(1100):
            color = random.randint(10, 100)
            particle_inst = particles.Particle(
                self.space,
                (
                    color,
                    color,
                    color,
                    random.randint(10, 50)),
                1,
                (0, 0),
                0,
                (self.current_map.width, self.current_map.height))
            particle_inst.rand_velocity()
            self.particles_list.append(particle_inst)
