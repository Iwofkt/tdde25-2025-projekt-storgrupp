import pygame
import pymunk
import random


class Particle:
    def __init__(self, space):
        self.color = (random.randint(0,255), random.randint(0,255), random.randint(0,255))
        self.size = 2/40
        self.mass = 0.01
        self.moment = pymunk.moment_for_circle(self.mass, self.size, 0)
        self.body = pymunk.Body(self.mass, self.moment)
        self.body.position = pymunk.Vec2d(10, 10)
        self.body.velocity = pymunk.Vec2d(1, 1)

        self.body.velocity_func = self.no_damping

        self.shape = pymunk.Circle(self.body, self.size)
        self.shape.elasticity = 0.8
        self.shape.friction = 0

        self.space = space
        self.space.add(self.body, self.shape)

    def no_damping(self, body, gravity, damping, dt):
        # Apply gravity but ignore damping completely
        pymunk.Body.update_velocity(body, gravity, 1.0, dt)

    def rand_velocity(self):
        self.body.velocity = pymunk.Vec2d(random.randint(-5, 5), random.randint(-5, 5))

    def update_screen(self, screen):
        pygame.draw.circle(screen, self.color, self.body.position * 40, self.size * 40)
