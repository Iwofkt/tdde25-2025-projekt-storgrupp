import random

import pygame
from pygame.locals import (
    K_UP, K_DOWN, K_LEFT, K_RIGHT, K_ESCAPE, K_SPACE,
    KEYDOWN, KEYUP, QUIT, K_w, K_a, K_s, K_d
)
from game.entities import circle_light
from game.entities import particles


class InputHandler:
    def __init__(self, space, game_world):
        # Used for better movement
        self.keys_pressed = {
            "accelerate": False,
            "decelerate": False,
            "rotate_left": False,
            "rotate_right": False,
            "shoot": False
        }
        self.running = True
        self.space = space
        self.game_world = game_world

    # -- Handle the events
    def handle_events(self, player_tank):
        for event in pygame.event.get():
            # Check if we receive a QUIT event (for instance, if the user press the
            # close button of the window) or if the user press the escape key.
            if event.type == QUIT or (event.type == KEYDOWN and event.key == K_ESCAPE):
                self.running = False

            if event.type == KEYDOWN:
                if event.key == K_SPACE and player_tank:
                    self.keys_pressed["shoot"] = True
                if event.key in (K_w, K_UP):
                    self.keys_pressed["accelerate"] = True
                if event.key in (K_s, K_DOWN):
                    self.keys_pressed["decelerate"] = True
                if event.key in (K_a, K_LEFT):
                    self.keys_pressed["rotate_left"] = True
                if event.key in (K_d, K_RIGHT):
                    self.keys_pressed["rotate_right"] = True

            if event.type == KEYUP:
                if event.key == K_SPACE and player_tank:
                    self.keys_pressed["shoot"] = False
                if event.key in (K_w, K_UP):
                    self.keys_pressed["accelerate"] = False
                if event.key in (K_s, K_DOWN):
                    self.keys_pressed["decelerate"] = False
                if event.key in (K_a, K_LEFT):
                    self.keys_pressed["rotate_left"] = False
                if event.key in (K_d, K_RIGHT):
                    self.keys_pressed["rotate_right"] = False

        # Handle tank controls
        if player_tank:
            self.handle_tank_controls(player_tank)

    def handle_tank_controls(self, player_tank):
        # Handle forward and backward movement
        if self.keys_pressed["accelerate"] and not self.keys_pressed["decelerate"]:
            player_tank.accelerate()
        elif self.keys_pressed["decelerate"] and not self.keys_pressed["accelerate"]:
            player_tank.decelerate()
        else:
            # Neither nor both are pressed stop acceleration
            player_tank.stop_moving()

        # Handle turning
        if self.keys_pressed["rotate_left"] and not self.keys_pressed["rotate_right"]:
            player_tank.turn_left()
        elif self.keys_pressed["rotate_right"] and not self.keys_pressed["rotate_left"]:
            player_tank.turn_right()
        else:
            # Neither nor both are pressed stop turning
            player_tank.stop_turning()

        if self.keys_pressed["shoot"]:
            bullet = player_tank.shoot(self.space)
            if bullet:
                for i in range(10):
                    particle_inst = particles.Particle(
                        self.space,
                        (random.randint(10, 200), random.randint(10, 200), 0, random.randint(50, 100)),
                        1,
                        bullet.body.position,
                        velocity=(bullet.body.angle + random.uniform(-0.5,0.5), 7)
                    )
                    self.game_world.particles_list.append(particle_inst)

                self.game_world.game_objects_list.append(bullet)
                light = circle_light.CircleLight(
                    bullet.body.position, (40, 40, 10), 8
                    )
                self.game_world.lights_list.append(light)
                bullet.follow = light
