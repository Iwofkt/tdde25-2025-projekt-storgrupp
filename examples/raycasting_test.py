# packages
import pygame
import sys
import math

# global constants
SCREEN_HEIGHT = 480
SCREEN_WIDTH = SCREEN_HEIGHT * 2
MAP_SIZE = 8
TILE_SIZE = int((SCREEN_WIDTH / 2) / MAP_SIZE)
MAX_DEPTH = 250
FOV = math.pi / 3
HALF_FOV = FOV / 2
CASTED_RAYS = 200
STEP_ANGLE = FOV / CASTED_RAYS

# global variables
player_x = (SCREEN_WIDTH / 2) / 2
player_y = (SCREEN_WIDTH / 2) / 2
player_angle = math.pi

# map
MAP = (
    "########"
    "# #    #"
    "# #  ###"
    "#      #"
    "#      #"
    "#  ##  #"
    "#   #  #"
    "########"
)

# init pygame
pygame.init()
win = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Raycasting Shadows")
clock = pygame.time.Clock()


# draw map
def draw_map():
    for row in range(8):
        for col in range(8):
            square = row * MAP_SIZE + col
            pygame.draw.rect(
                win,
                (60, 60, 60) if MAP[square] == "#" else (30, 30, 30),
                (col * TILE_SIZE, row * TILE_SIZE, TILE_SIZE - 2, TILE_SIZE - 2),
            )


# raycasting light and shadow system
def cast_light():
    start_angle = player_angle - HALF_FOV
    light_points = []

    for ray in range(CASTED_RAYS):
        for depth in range(MAX_DEPTH):
            target_x = player_x - math.sin(start_angle) * depth
            target_y = player_y + math.cos(start_angle) * depth

            col = int(target_x / TILE_SIZE)
            row = int(target_y / TILE_SIZE)
            square = row * MAP_SIZE + col

            if square >= 0 and square < len(MAP) and MAP[square] == "#":
                light_points.append((target_x, target_y))
                break
        else:
            # if no wall hit, use max distance point
            target_x = player_x - math.sin(start_angle) * MAX_DEPTH
            target_y = player_y + math.cos(start_angle) * MAX_DEPTH
            light_points.append((target_x, target_y))

        start_angle += STEP_ANGLE

    # create a dark overlay
    shadow_surface = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
    shadow_surface.fill((0, 0, 0, 230))  # mostly dark

    # draw light cone polygon
    pygame.draw.polygon(
        shadow_surface, (0, 0, 0, 0), [(player_x, player_y)] + light_points
    )

    # blend it onto the screen
    win.blit(shadow_surface, (0, 0))


# main game loop
while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit(0)

    # clear and draw world
    win.fill((20, 20, 20))
    draw_map()

    # draw light/shadows
    cast_light()

    # draw player
    pygame.draw.circle(win, (255, 100, 100), (int(player_x), int(player_y)), 6)
    pygame.draw.line(
        win,
        (255, 255, 100),
        (player_x, player_y),
        (
            player_x - math.sin(player_angle) * 30,
            player_y + math.cos(player_angle) * 30,
        ),
        2,
    )

    # player movement
    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT]:
        player_angle -= 0.1
    if keys[pygame.K_RIGHT]:
        player_angle += 0.1
    if keys[pygame.K_UP]:
        player_x += -math.sin(player_angle) * 5
        player_y += math.cos(player_angle) * 5
    if keys[pygame.K_DOWN]:
        player_x -= -math.sin(player_angle) * 5
        player_y -= math.cos(player_angle) * 5

    pygame.display.flip()
    clock.tick(30)
