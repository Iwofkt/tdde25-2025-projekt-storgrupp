import pymunk
from typing import Any, Optional

from settings import COLLISION_TYPE


class CollisionHandler:
    """Register and handle collision callbacks for the game physics.

    The handler wires pymunk collision callbacks to game-specific logic
    (bullets hitting boxes, players, etc.) and provides small helpers
    to safely remove objects from the physics space and game lists.
    """

    def __init__(self, space: pymunk.Space, game_world, sound_player) -> None:
        self.space = space
        self.game_world = game_world
        self.sound_player = sound_player

        # Map of what should happen when a bullet hits each type
        bullet_collision_map = {
            COLLISION_TYPE["wooden_box"]: self.handle_bullet_hits_wood,
            COLLISION_TYPE["stone_box"]: self.handle_bullet_hits_stone,
            COLLISION_TYPE["metal_box"]: self.handle_bullet_hits_metal,
            COLLISION_TYPE["barrier"]: self.handle_bullet_hits_stone,
            COLLISION_TYPE["player"]: self.handle_bullet_hits_player,
            COLLISION_TYPE["bullet"]: self.handle_bullet_hits_bullet,
        }

        # Register handlers
        for target_type, handler in bullet_collision_map.items():
            ch = self.space.add_collision_handler(COLLISION_TYPE["bullet"], target_type)
            ch.pre_solve = handler

        ray_ch = self.space.add_collision_handler(
            COLLISION_TYPE["player"], COLLISION_TYPE["raycast"]
        )
        ray_ch.pre_solve = self.handle_ray_hits_player
        ray_ch.separate = self.handle_ray_player_separate

    @staticmethod
    def get_bullet_and_other(arb: Any) -> Any:
        """Return (bullet_shape, other_shape) from an arbiter.

        Args:
            arb: The pymunk arbiter passed into collision callbacks.
        """
        a, b = arb.shapes
        if a.collision_type == COLLISION_TYPE["bullet"]:
            return a, b
        return b, a

    @staticmethod
    def get_player(arb: Any) -> Any:
        """Return the player shape from an arbiter.

        Args:
            arb: The pymunk arbiter passed into collision callbacks.
        """
        a, b = arb.shapes
        if a.collision_type == COLLISION_TYPE["player"]:
            return a
        return b

    def safe_remove(self, obj: Any, list_ref: Optional[list] = None) -> None:
        """Remove an object from the pymunk `space` and optionally from a list.

        The removal is best-effort and ignores exceptions (useful during
        teardown when objects may already be removed).
        """
        try:
            self.space.remove(obj.shape, obj.shape.body)
        except Exception:
            pass

        if list_ref and obj in list_ref:
            list_ref.remove(obj)

    def handle_bullet_hits_bullet(self, arb, space, data):
        """
        Bullet destroys wooden box and itself.
        """
        bullet_shape, break_shape = self.get_bullet_and_other(arb)

        bullet = bullet_shape.parent
        breakable = break_shape.parent

        self.game_world.obj_hit(breakable, ((10, 200), (10, 200), (0, 0)), (1, 1), 5, 1)
        self.safe_remove(bullet, self.game_world.game_objects_list)
        self.safe_remove(breakable, self.game_world.game_objects_list)
        self.safe_remove(breakable, self.game_world.boxes_list)

        return True

    def handle_bullet_hits_wood(self, arb, space, data):
        """
        Bullet destroys wooden box and itself.
        """
        bullet_shape, break_shape = self.get_bullet_and_other(arb)

        bullet = bullet_shape.parent
        breakable = break_shape.parent

        self.game_world.obj_hit(breakable, ((70, 110), (40, 60), (40, 60)), (1, 4), 15)
        self.game_world.obj_hit(breakable, ((10, 200), (10, 200), (0, 0)), (1, 1), 5, 1)
        self.safe_remove(bullet, self.game_world.game_objects_list)
        self.safe_remove(breakable, self.game_world.game_objects_list)
        self.safe_remove(breakable, self.game_world.boxes_list)
        self.sound_player.play("wood_hit.mp3")

        return True

    def handle_bullet_hits_metal(self, arb, space, data):
        """
        Bullet is destroyed.
        """
        bullet_shape, _ = self.get_bullet_and_other(arb)
        bullet = bullet_shape.parent

        self.game_world.obj_hit(bullet, ((10, 20), (10, 20), (5, 10)), (1, 1), 4, 1)
        self.game_world.obj_hit(bullet, ((10, 200), (10, 200), (0, 0)), (1, 1), 5, 1)
        self.safe_remove(bullet, self.game_world.game_objects_list)
        self.sound_player.play("metal_hit.mp3")
        return True

    def handle_bullet_hits_stone(self, arb, space, data):
        """
        Bullet is destroyed.
        """
        bullet_shape, _ = self.get_bullet_and_other(arb)
        bullet = bullet_shape.parent

        self.game_world.obj_hit(bullet, ((10, 20), (10, 20), (5, 10)), (1, 1), 4, 1)
        self.game_world.obj_hit(bullet, ((10, 200), (10, 200), (0, 0)), (1, 1), 5, 1)
        self.safe_remove(bullet, self.game_world.game_objects_list)
        self.sound_player.play("stone_hit.mp3")
        return True

    def handle_bullet_hits_player(self, arb, space, data):
        """
        Bullet destroys kills player and gets destroyed.
        """
        bullet_shape, player_shape = self.get_bullet_and_other(arb)

        bullet = bullet_shape.parent
        player = player_shape.parent

        self.safe_remove(bullet, self.game_world.game_objects_list)
        self.game_world.obj_hit(player, ((60, 100), (0, 20), (0, 20)), (2, 4), 8)
        if player.reset():
            self.game_world.flag_inst.is_on_tank = False
        self.sound_player.play("death.mp3")
        return True

    def handle_ray_hits_player(self, arb, space, data):

        player_shape = self.get_player(arb)

        player = player_shape.parent

        if not player == self.game_world.get_player_tank():
            player.show = True

        return True

    def handle_ray_player_separate(self, arb, space, data):
        """
        Called when raycast stops colliding with a player
        """
        player_shape = self.get_player(arb)

        player = player_shape.parent

        if player != self.game_world.get_player_tank():
            player.show = False

        return True
