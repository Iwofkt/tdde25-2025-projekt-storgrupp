# TDDE25 project – Capture the Flag

Final project for [TDDE25](https://www.ida.liu.se/~TDDE25/index.en.shtml) (Software Development Project) at Linköping University.  
A tank game where players compete to capture the flag, built in Python with Pygame and Pymunk.

## Features

- **Tank combat** – Move, turn, and shoot opponents  
- **Flag mechanics** – Grab the flag and return it to your base to win  
- **Destructible environments** – Wooden boxes can be destroyed; stone and metal are indestructible  
- **AI opponents** – Computer-controlled tanks with basic decision-making  
- **Sound & visuals** – Custom sprites, particle effects, dynamic lighting, and audio feedback  
- **Multiple maps** – Different layouts with varying difficulty  

## Project Structure

```
├── game/
│   ├── core/               # Game loop, world management, menu system
│   ├── entities/            # Tanks, bullets, boxes, flags, bases
│   │   ├── game_objects/     # Base classes for physics and visible objects
│   │   ├── light_objects/    # Dynamic lighting effects
│   │   ├── text_objects/     # Score display, highscore handling
│   │   └── raycasting/       # Line-of-sight calculations for AI
│   ├── maps/                # Map loading and tile management
│   └── utils/               # AI, collision handling, input, rendering, sound
├── assets/                  # Sprites (.png) and sound effects (.mp3)
├── config/                  # Game settings
├── examples/                # Demo scripts (raycasting, bouncing balls, etc.)
├── main.py                  # Entry point
├── requirements.txt         # Dependencies (pygame, pymunk)
└── setup.sh                 # Virtual environment setup script
```

## Getting Started

### Prerequisites
- Python 3.8 or higher
- [Git](https://git-scm.com/)

### Installation

1. Clone the repository:
   ```bash
   git clone <your-repo-url>
   cd <repo-folder>
   ```

2. Set up a Python virtual environment and install dependencies:
   ```bash
   source setup.sh
   ```
   This script creates a virtual environment (if not already present) and installs the required libraries (pygame, pymunk).  
   The environment must be activated **every time** you work on the project. If you use an IDE like VSCode, [configure the interpreter](https://code.visualstudio.com/docs/python/environments#_select-and-activate-an-environment) to point to the environment folder (`.venv/`).

3. Start the game:
   ```bash
   python3 main.py
   ```

### Controls
- **Arrow keys** – Move and turn
- **Space / Enter** – Shoot
- **ESC** – Exit to menu / quit

## About the Course

TDDE25 is a project course for Computer Science students at Linköping University. Students work in teams to design and implement a complete game, applying software engineering principles, version control, and project documentation.

- [Course page](https://www.ida.liu.se/~TDDE25/index.en.shtml)  
- [Course information](https://www.ida.liu.se/~TDDE25/info/courseinfo.en.shtml)  
- [Project guidelines](https://www.ida.liu.se/~TDDE25/project/description.en.shtml)
