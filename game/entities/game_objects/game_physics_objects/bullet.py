import pymunk
import config.settings as settings
#from config.settings import BULLET_SPEED, TILE_SIZE, COLLISION_TYPE
from game.entities.game_objects.game_physics_objects.game_physics_object import GamePhysicsObject


class Bullet(GamePhysicsObject):
    def __init__(self, x, y, orientation, sprite, bullet_speed, space):
        super().__init__(x, y, orientation, sprite, space, True)
        self.shape.collision_type = settings.COLLISION_TYPE["bullet"]

        self.follow = None
        self.bullet_speed = bullet_speed
    def update(self):
        self.body.velocity = pymunk.Vec2d(0, self.bullet_speed).rotated(self.body.angle)