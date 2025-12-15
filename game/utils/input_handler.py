import pygame
from typing import Any, Dict, Optional
from pygame.locals import (
    K_UP,
    K_DOWN,
    K_LEFT,
    K_RIGHT,
    K_ESCAPE,
    K_SPACE,
    KEYDOWN,
    KEYUP,
    QUIT,
    K_w,
    K_a,
    K_s,
    K_d,
)



class InputHandler:
    """
    Handle input events for menu and gameplay.

    This class centralizes event processing and stores a small internal
    state of currently pressed keys to allow smooth tank controls.
    """

    def __init__(self, space) -> None:
        self.space = space

        # boolean used to say if game is running or not
        self.running: bool = True

        # Used for smoother tank controls
        self.keys_pressed: Dict[str, bool] = {
            "accelerate": False,
            "decelerate": False,
            "rotate_left": False,
            "rotate_right": False,
            "shoot": False,
        }

    def handle_menu(self) -> None:
        """
        Process events while the game is in the menu state.

        (Only handles quitting)
        """
        for event in pygame.event.get():
            if event.type == QUIT or (event.type == KEYDOWN and event.key == K_ESCAPE):
                self.running = False

    def handle_game(self, game_world) -> None:
        """
        Process events during gameplay and update internal key states.
        """
        for event in pygame.event.get():

            # stop the game if escape or window x is pressed
            if event.type == QUIT or (event.type == KEYDOWN and event.key == K_ESCAPE):
                self.running = False

            # if a key is released or press run _update_key_from_event
            if event.type in (KEYDOWN, KEYUP):
                is_down = event.type == KEYDOWN
                self._update_key_from_event(event.key, is_down, game_world.get_player_tank())

        # After we have handeld all the keypresses, lets control the tank
        self.handle_tank_controls(game_world)

    def _update_key_from_event(
        self, key: int, is_down: bool, player_tank
    ) -> None:
        """Translate a pygame key event into an internal key state update.

        The mapping supports both WASD and arrow keys.
        """
        # Space (shoot) handled separately because it depends on having a player
        if key == K_SPACE:
            self.keys_pressed["shoot"] = is_down
            return

        mapping = {
            (K_w, K_UP): "accelerate",
            (K_s, K_DOWN): "decelerate",
            (K_a, K_LEFT): "rotate_left",
            (K_d, K_RIGHT): "rotate_right",
        }

        for key_group, name in mapping.items():
            if key in key_group:
                self.keys_pressed[name] = is_down
                return

    def handle_tank_controls(self, game_world) -> None:
        """
        Apply the current key states to the provided player tank.
        """
        player_tank = game_world.get_player_tank()
        # -- MOVEMENT -- #

        # Forwards and backwards
        if self.keys_pressed["accelerate"] and not self.keys_pressed["decelerate"]:
            player_tank.accelerate()
        elif self.keys_pressed["decelerate"] and not self.keys_pressed["accelerate"]:
            player_tank.decelerate()
        else:
            player_tank.stop_moving()

        # Rotating
        if self.keys_pressed["rotate_left"] and not self.keys_pressed["rotate_right"]:
            player_tank.turn_left()
        elif self.keys_pressed["rotate_right"] and not self.keys_pressed["rotate_left"]:
            player_tank.turn_right()
        else:
            player_tank.stop_turning()

        # -- SHOOTING -- #
        if self.keys_pressed["shoot"]:
            bullet = player_tank.shoot(self.space)

            if bullet is not None:
                game_world.add_bullet(bullet)
