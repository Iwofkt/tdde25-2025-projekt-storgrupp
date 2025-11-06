# ai.py
This class holds references for the tank, and AI tanks, map and game objects. It mSanages the flag,  current paths and movement cycles of AI tanks. 

**decide()**  is the main control loop. It runes every tick and decides what the AI tank should do next. Could say it's the AI:s brain function.

**find_shortest_path()** is used to determine the shortest route to the target (flag or home base). Navigation function.

#### Class Ai 
It's in the class Ai, where the most important functions are located, such as those above. It's the core of the games AI. A lot of things are still incomplete, which needs fixing before implementing. 


# maps.py
#### Class map
The class is the blueprint of the game map, width, height, grids, spawn areas and the flag postition. Important to understand is that the grids uses tile cordinates, whereas spawns and flag uses float tile coords (0.5, 0.5). **map0**, size is 9x9, 4 spawns (in corners), 1 flag at (4.5, 4.5). **map1** size 15x11, 6 spawns (four corners + mid - top/bot)and 1 flag at (7.5, 7.5). **map2** size 10x5, two team layout, 2 spawns and 1 flag at (5, 2.5).

**NOTICE** -- We need to convert betweeen degrees and radians. The AI uses radians but the spawn angles are in degrees.

# ctf.py
This is the main file starting with creating a display, a clock and a physics engine. It's divided into two sections, initialisation and main loop. To run the game, type: 'python3 ctf.py' to exit press ESCAPE.

# gameobjects.py
GameObject is mainly used for visuals
GamePhysicsObject adds physics
Tank, Box, Flag is the games entities
Movement, collisions and rendering are all managed throguh Pymunk and Pygame.
**NOTICE** Shooting and other intercations are still to be completed. 

# images.py
Does not need much explaining. In this python module there is image assets used for the game, such as tiles, tanks, boxes, flags etc. (The images are prescaled i think).