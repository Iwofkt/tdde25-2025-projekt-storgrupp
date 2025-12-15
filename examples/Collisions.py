import pygame
import pymunk
import pymunk.pygame_util

pygame.init()
screen = pygame.display.set_mode((800, 600))
clock = pygame.time.Clock()
draw_options = pymunk.pygame_util.DrawOptions(screen)

space = pymunk.Space()
space.gravity = (0, 900)

# Define collision types
BALL_TYPE = 1
GROUND_TYPE = 2

# Create a ball
ball_body = pymunk.Body(1, pymunk.moment_for_circle(1, 0, 20))
ball_body.position = 400, 100
ball_shape = pymunk.Circle(ball_body, 20)
ball_shape.collision_type = BALL_TYPE
ball_shape.elasticity = 0.8
ball_shape.friction = 0.5
space.add(ball_body, ball_shape)

# Create ground
ground_body = pymunk.Body(body_type=pymunk.Body.STATIC)
ground_shape = pymunk.Segment(ground_body, (0, 500), (800, 500), 5)
ground_shape.collision_type = GROUND_TYPE
ground_shape.elasticity = 0.8
space.add(ground_body, ground_shape)


# ===== NEW COLLISION HANDLER SYSTEM =====
def handle_collision(arbiter, space, data):
    shape_a, shape_b = arbiter.shapes

    # Check if this is a ball-ground collision
    if (
        shape_a.collision_type == BALL_TYPE and shape_b.collision_type == GROUND_TYPE
    ) or (
        shape_a.collision_type == GROUND_TYPE and shape_b.collision_type == BALL_TYPE
    ):
        print("Ball hit the ground!")
        print(f"Ball position: {ball_body.position}")
        print(f"Impact force: {arbiter.total_ke}")

    return True


# Register the collision handler
space.on_collision = handle_collision

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    screen.fill((255, 255, 255))
    space.debug_draw(draw_options)
    space.step(1 / 60.0)
    pygame.display.flip()
    clock.tick(60)

pygame.quit()
