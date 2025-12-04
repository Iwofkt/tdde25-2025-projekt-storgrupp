import pygame.time

import config.settings as settings
from game.entities.game_objects.game_physics_objects.game_physics_object import GamePhysicsObject
from game.entities.game_objects.game_physics_objects.bullet import Bullet
from game.utils.image_loader import get_bullet
import math
import pymunk


def clamp(min_max, value):
    """
    Convenient helper function to bound a value to a specific interval.
    """
    return min(max(-min_max, value), min_max)


class Tank(GamePhysicsObject):
    """
    Extends GamePhysicsObject and handles aspects which are specific to our tanks.
    """

    # Constant values for the tank, acessed like: Tank.ACCELERATION
    # You can add more constants here if needed later
    #FLAG_MAX_SPEED = settings.TANK_NORMAL_MAX_SPEED * 0.5

    @staticmethod
    def get_flag_max_speed():
        return settings.TANK_NORMAL_MAX_SPEED * 0.5

    def __init__(self, x, y, orientation, sprite, space):
        super().__init__(x, y, orientation, sprite, space, True)
        # Define variable used to apply motion to the tanks
        self.ai = None
        self.acceleration = 0  # 1 forward, 0 for stand still, -1 for backwards
        self.rotation = 0  # 1 clockwise, 0 for no rotation, -1 counter clockwise

        self.flag = None                      # This variable is used to access the flag object, if the current tank is carrying the flag
        self.max_speed = settings.TANK_NORMAL_MAX_SPEED          # Impose a maximum speed to the tank
        self.TANK_ACCELERATION = settings.TANK_ACCELERATION
        self.bullet_speed = settings.BULLET_SPEED
        self.start_position = pymunk.Vec2d(x, y)        # Define the start position, which is also the position where the tank has to return with the flag
        self.show = True

        self.shape.collision_type = settings.COLLISION_TYPE["player"]
        self.last_shot = 0
        self.last_respawn = 0

    def accelerate(self):
        """ Call this function to make the tank move forward. """
        self.acceleration = 1

    def stop_moving(self):
        """ Call this function to make the tank stop moving. """
        self.acceleration = 0
        self.body.velocity = pymunk.Vec2d.zero()

    def decelerate(self):
        """ Call this function to make the tank move backward. """
        self.acceleration = -1

    def turn_left(self):
        """ Makes the tank turn left (counter clock-wise). """
        self.rotation = -1

    def turn_right(self):
        """ Makes the tank turn right (clock-wise). """
        self.rotation = 1

    def stop_turning(self):
        """ Call this function to make the tank stop turning. """
        self.rotation = 0
        self.body.angular_velocity = 0

    def update(self):
        """
        A function to update the objects coordinates. Gets called at every tick of the game.
        """

        # Creates a vector in the direction we want accelerate / decelerate
        # Use the per-instance acceleration so changes at runtime are respected
        acceleration_vector = pymunk.Vec2d(
            0, self.TANK_ACCELERATION * self.acceleration
        ).rotated(self.body.angle)
        # Applies the vector to our velocity
        self.body.velocity += acceleration_vector

        # Makes sure that we dont exceed our speed limit
        velocity = clamp(self.max_speed, self.body.velocity.length)
        self.body.velocity = pymunk.Vec2d(velocity, 0).rotated(self.body.velocity.angle)

        # Updates the rotation
        # Use per-instance acceleration here as well (keeps behavior consistent)
        self.body.angular_velocity += self.rotation * self.TANK_ACCELERATION
        self.body.angular_velocity = clamp(self.max_speed, self.body.angular_velocity)

    def post_update(self):
        # If the tank carries the flag, then update the positon of the flag
        if (self.flag is not None):
            self.flag.x = self.body.position[0]
            self.flag.y = self.body.position[1]
            self.flag.orientation = -math.degrees(self.body.angle)
        # Else ensure that the tank has its normal max speed
        else:
            # Respect AI difficulty scaling for non-player tanks.
            if getattr(self, "ai", None) is None:
                # Player tank
                self.max_speed = settings.TANK_NORMAL_MAX_SPEED
                self.TANK_ACCELERATION = settings.TANK_ACCELERATION
                self.bullet_speed = settings.BULLET_SPEED
            else:
                # AI controlled tank should keep AI scaling
                self.max_speed = settings.TANK_NORMAL_MAX_SPEED * settings.AI_DIFFICULTY
                self.TANK_ACCELERATION = settings.TANK_ACCELERATION * settings.AI_DIFFICULTY
                self.bullet_speed = settings.BULLET_SPEED * settings.AI_DIFFICULTY

    def try_grab_flag(self, flag):
        """
        Call this function to try to grab the flag, if the flag is not on other tank
            and it is close to the current tank, then the current tank will grab the flag.
        """
        # Check that the flag is not on other tank
        if not flag.is_on_tank:
            # Check if the tank is close to the flag
            flag_pos = pymunk.Vec2d(flag.x, flag.y)
            if (flag_pos - self.body.position).length < 0.5:
                # Grab the flag !
                self.flag = flag
                flag.is_on_tank = True
                self.max_speed = Tank.get_flag_max_speed()
                #self.max_speed = Tank.FLAG_MAX_SPEED

    def has_won(self):
        """ Check if the current tank has won (if it is has the flag and it is close to its start position). """
        return self.flag is not None and (self.start_position - self.body.position).length < 0.2

    def shoot(self, space: pymunk.Space):
        """
        Call this function to shoot a missile
        """
        bullet_position = self.body.position + pymunk.Vec2d(-0.2, 0.5).rotated(self.body.angle)
        now = pygame.time.get_ticks()
        ready = (now - self.last_shot) > settings.SHOOT_DELAY

        # Only shoot if the shoot delay time has passed
        if ready:
            self.last_shot = now
            # Create the bullet
            bullet = Bullet(
                bullet_position.x,
                bullet_position.y,
                math.degrees(self.body.angle),
                get_bullet(),
                self.bullet_speed,
                space)
            return bullet
        return None

    def reset(self):
        """ Resets the tank to its start position and orientation """
        now = pygame.time.get_ticks()
        ready = (now - self.last_respawn) > settings.RESPAWN_PROTECTION
        if ready:
            self.last_respawn = now
            self.body.position = self.start_position
            self.body.angle = 0
            self.body.velocity = pymunk.Vec2d.zero()
            self.body.angular_velocity = 0
            self.acceleration = 0
            self.rotation = 0
            self.flag = None
            # Reset speeds respecting AI scaling
            if getattr(self, "ai", None) is None:
                self.max_speed = settings.TANK_NORMAL_MAX_SPEED
                self.TANK_ACCELERATION = settings.TANK_ACCELERATION
                self.bullet_speed = settings.BULLET_SPEED
            else:
                self.max_speed = settings.TANK_NORMAL_MAX_SPEED * settings.AI_DIFFICULTY
                self.TANK_ACCELERATION = settings.TANK_ACCELERATION * settings.AI_DIFFICULTY
                self.bullet_speed = settings.BULLET_SPEED * settings.AI_DIFFICULTY
            if self.ai:
                self.ai.reset()
            return True
        return False

