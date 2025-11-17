import pymunk

from config.settings import COLLISION_TYPE

class CollisionHandler:
    def __init__(self, space: pymunk.Space, game_world):
        self.space = space
        self.game_world = game_world

        bullet_wood_handler = self.space.add_collision_handler(
            COLLISION_TYPE["bullet"],
            COLLISION_TYPE["wooden_box"]
        )
        bullet_wood_handler.pre_solve = self.collision_bullet_wood

        bullet_stone_handler = self.space.add_collision_handler(
            COLLISION_TYPE["bullet"],
            COLLISION_TYPE["stone_box"]
        )
        bullet_stone_handler.pre_solve = self.collision_bullet_stone


        bullet_metal_handler = self.space.add_collision_handler(
            COLLISION_TYPE["bullet"],
            COLLISION_TYPE["metal_box"]
        )
        bullet_metal_handler.pre_solve = self.collision_bullet_stone

    def collision_bullet_wood(self, arb, space, data):
        # Identify which shape is the bullet, which is the box
        if arb.shapes[0].collision_type == COLLISION_TYPE["bullet"]:
            bullet_shape = arb.shapes[0]
            box_shape = arb.shapes[1]
        else:
            bullet_shape = arb.shapes[1]
            box_shape = arb.shapes[0]

        bullet_obj = bullet_shape.parent
        box_obj = box_shape.parent

        # Remove from physics engine
        self.space.remove(bullet_shape, bullet_shape.body)
        self.space.remove(box_shape, box_shape.body)

        # Safely remove from game lists
        if box_obj in self.game_world.boxes_list:
            self.game_world.boxes_list.remove(box_obj)

        if bullet_obj in self.game_world.game_objects_list:
            self.game_world.game_objects_list.remove(bullet_obj)

        return True

        return True

    def collision_bullet_stone(self, arb, space, data):
        # Identify which shape is the bullet
        if arb.shapes[0].collision_type == COLLISION_TYPE["bullet"]:
            bullet_shape = arb.shapes[0]
        else:
            bullet_shape = arb.shapes[1]

        bullet_obj = bullet_shape.parent

        self.space.remove(bullet_shape, bullet_shape.body)

        if bullet_obj in self.game_world.game_objects_list:
            self.game_world.game_objects_list.remove(bullet_obj)
        return True

    def collision_bullet_metal(self, arb, space, data):
        # Identify which shape is the bullet
        if arb.shapes[0].collision_type == COLLISION_TYPE["bullet"]:
            bullet_shape = arb.shapes[0]
        else:
            bullet_shape = arb.shapes[1]

        bullet_obj = bullet_shape.parent

        self.space.remove(bullet_shape, bullet_shape.body)

        if bullet_obj in self.game_world.game_objects_list:
            self.game_world.game_objects_list.remove(bullet_obj)

