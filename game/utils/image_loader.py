"""
Graphics assets for the game - LAZY LOADING VERSION
"""

import pygame
import os
from typing import List

# Go up 2 levels from game/utils/ to get to project root
main_dir = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def load_image(file: str) -> pygame.Surface:
    """Load an image from the assets/data directory.

    Args:
        file: Relative filename inside `assets/data`.

    Returns:
        A converted pygame.Surface with per-pixel alpha.
    """
    # Now points to assets/data/ from project root
    file_path = os.path.join(main_dir, "assets", "sprites", file)
    try:
        surface = pygame.image.load(file_path)
    except pygame.error:
        raise SystemExit(
            'Could not load image "%s" %s' % (file_path, pygame.get_error())
        )
    return surface.convert_alpha()


# Storage variables for loaded images (start as None)
_explosion = None
_grass = None
_rockbox = None
_metalbox = None
_woodbox = None
_flag = None
_bullet = None
_tanks = None
_bases = None
_menu_background = None


# Getter functions that load images on first use
def get_explosion() -> pygame.Surface:
    global _explosion
    if _explosion is None:
        _explosion = load_image("explosion.png")
    return _explosion


def get_grass() -> pygame.Surface:
    global _grass
    if _grass is None:
        _grass = load_image("grass.png")
    return _grass


def get_rockbox() -> pygame.Surface:
    global _rockbox
    if _rockbox is None:
        _rockbox = load_image("rockbox.png")
    return _rockbox


def get_metalbox() -> pygame.Surface:
    global _metalbox
    if _metalbox is None:
        _metalbox = load_image("metalbox.png")
    return _metalbox


def get_woodbox() -> pygame.Surface:
    global _woodbox
    if _woodbox is None:
        _woodbox = load_image("woodbox.png")
    return _woodbox


def get_flag() -> pygame.Surface:
    global _flag
    if _flag is None:
        _flag = load_image("flag.png")
    return _flag


def get_bullet() -> pygame.Surface:
    global _bullet
    if _bullet is None:
        bullet_img = load_image("bullet.png")
        bullet_img = pygame.transform.scale(bullet_img, (10, 10))
        _bullet = pygame.transform.rotate(bullet_img, -90)
    return _bullet


def get_tanks() -> List[pygame.Surface]:
    global _tanks
    if _tanks is None:
        _tanks = [
            load_image("tank_orange.png"),
            load_image("tank_blue.png"),
            load_image("tank_white.png"),
            load_image("tank_yellow.png"),
            load_image("tank_red.png"),
            load_image("tank_gray.png"),
        ]
    return _tanks


def get_bases() -> List[pygame.Surface]:
    global _bases
    if _bases is None:
        _bases = [
            load_image("base_orange.png"),
            load_image("base_blue.png"),
            load_image("base_white.png"),
            load_image("base_yellow.png"),
            load_image("base_red.png"),
            load_image("base_gray.png"),
        ]
    return _bases


def get_menu_background() -> pygame.Surface:
    global _menu_background
    
    if _menu_background is None:
        _menu_background = load_image("menu_background.png")
    return _menu_background
