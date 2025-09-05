Python Space Invaders

A modern remake of the classic Space Invaders arcade game built with Python and Pygame.
Shoot down aliens, defend your base, and aim for the highest score!

Features

Smooth spaceship controls (move & shoot with cooldown system).

Multiple alien types with different point values.

Mystery Ship that appears randomly for bonus points.

Obstacles that can be destroyed by lasers.

Score tracking & persistent high score system.

3 lives system with game over and level complete screens.

Retro-style sounds, graphics, and fonts for an authentic vibe.

Project Structure
SpaceInvaders/
│── main.py
│── game.py
│── spaceship.py
│── alien.py
│── obstacle.py
│── laser.py
│── highscore.txt
│
├── Graphics/
│   ├── spaceship.png
│   ├── alien_1.png
│   ├── alien_2.png
│   ├── alien_3.png
│   └── mystery.png
│
├── Sounds/
│   ├── explosion.ogg
│   ├── laser.ogg
│   └── music.ogg
│
└── Font/
    └── monogram.ttf

Controls

Arrow Keys (← →) → Move spaceship

Spacebar → Shoot laser

R → Restart after game over

Technologies Used

Python 3.11

Pygame (Community Edition)

SDL2 (via Pygame)

Custom pixel graphics & retro sound effects