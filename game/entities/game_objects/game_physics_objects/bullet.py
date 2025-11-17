import pymunk
from config.settings import BULLET_SPEED, TILE_SIZE, COLLISION_TYPE
from game.entities.game_objects.game_physics_objects.game_physics_object import GamePhysicsObject


class Bullet(GamePhysicsObject):
    def __init__(self, x, y, orientation, sprite, space):
        super().__init__(x, y, orientation, sprite, space, True)
        self.shape.collision_type = COLLISION_TYPE["bullet"]

        self.follow = None

    def update(self):
        self.body.velocity = pymunk.Vec2d(0, BULLET_SPEED).rotated(self.body.angle)

    def post_update(self):
        self.follow.position = self.body.position * TILE_SIZE