# ctf

## Imports

Updated imports to:
```python
import pygame
import pymunk
from pygame.locals import (
    K_UP, K_DOWN, K_LEFT, K_RIGHT, K_ESCAPE, K_SPACE,
    KEYDOWN, KEYUP, QUIT
)

```
from
```python
import pygame
from pygame.locals import *
from pygame.color import *
import pymunk
```
according to pep 8

**OBS** The import of pygame.colors might be needed in the future but at time of formating it was unused.

## Movement

For movement i first implemented a dict under variables:
```python
# Used for better movement
keys_pressed = {
    K_UP: False,
    K_DOWN: False,
    K_LEFT: False,
    K_RIGHT: False
}
```

Then i added code according to the tutorial starting with:

```python
# <INSERT GENERATE BACKGROUND>
```
Ending up with:

```python
# -- Generate the background
background = pygame.Surface(screen.get_size())

#   Copy the grass tile all over the level area
for x in range(0, current_map.width):
    for y in range(0, current_map.height):
        # The call to the function "blit" will copy the image
        # contained in "images.grass" into the "background"
        # image at the coordinates given as the second argument
        background.blit(images.grass, (x*images.TILE_SIZE, y*images.TILE_SIZE))
```

`# -- Generate the background` creates a new surface (image) that's the same size as the game screen 