import pygame
import pymunk

pygame.init()
screen = pygame.display.set_mode((600, 600))
clock = pygame.time.Clock()
font = pygame.font.SysFont("Arial", 16)

# Physics setup
space = pymunk.Space()
space.gravity = (0, 900)

# Add a falling ball
ball_body = pymunk.Body(1, 1666)
ball_body.position = 300, 100
ball_shape = pymunk.Circle(ball_body, 20)
space.add(ball_body, ball_shape)

# Timing variables
physics_steps_per_frame = 1
dt = 1.0 / 60.0  # Fixed physics timestep
total_physics_time = 0
frame_count = 0

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # PROGRESS PHYSICS TIME FORWARD
    for x in range(physics_steps_per_frame):
        space.step(dt)  # Physics always advances by 1/60 second
        total_physics_time += dt  # Track total simulated time

    frame_count += 1

    # Draw everything
    screen.fill((0, 0, 0))

    # Draw the ball
    pygame.draw.circle(screen, (255, 0, 0),
                       (int(ball_body.position.x), int(ball_body.position.y)), 20)

    # Display timing info
    info = [
        f"Graphics FPS: {clock.get_fps():.1f}",
        f"Frame count: {frame_count}",
        f"Physics steps: {physics_steps_per_frame} per frame",
        f"Physics timestep: {dt:.4f} seconds",
        f"Total physics time simulated: {total_physics_time:.2f} seconds",
        f"Ball Y position: {ball_body.position.y:.1f}",
        "Note: Physics runs at fixed 60Hz, graphics at variable FPS"
    ]

    for i, line in enumerate(info):
        color = (255, 255, 255) if i < 4 else (255, 255, 0)
        text = font.render(line, True, color)
        screen.blit(text, (20, 20 + i * 25))

    pygame.display.flip()
    clock.tick(60)  # Target 60 FPS for graphics

pygame.quit()