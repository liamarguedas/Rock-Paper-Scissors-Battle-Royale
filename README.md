# Rock Paper Scissors: Battle Royale

This project is a "Battle Royale" simulation of the classic Rock, Paper, Scissors game, built with Python and Pygame. Watch as three factions—Rocks, Papers, and Scissors—move randomly across a canvas, battling for supremacy. When two different elements collide, the winning element converts the loser into one of its own. The simulation continues until one faction dominates the battlefield.

## Features

*   **Visual Simulation:** Watch the elements move and interact on a graphical canvas.
*   **Classic Game Logic:** Follows the timeless rules: Rock crushes Scissors, Scissors cuts Paper, and Paper covers Rock.
*   **Conversion Mechanic:** When an element is defeated, it is converted to the winner's type, creating a dynamic and evolving battlefield.
*   **Real-time Scoreboard:** A live counter displays the current population of Rocks, Papers, and Scissors.
*   **Killfeed:** A scrolling feed shows the most recent conversions, letting you track the action as it happens.
*   **Boundary Detection:** Elements intelligently bounce off the screen edges to stay within the play area.

## How It Works

The simulation uses the `pygame` library to handle graphics, movement, and collision detection.

1.  **Initialization:** The game starts by spawning an equal number of Rocks, Papers, and Scissors in separate quadrants of the screen.
2.  **Movement:** Each element is assigned a random direction and moves at a constant speed. If an element hits a wall, it ricochets in a new random direction.
3.  **Collision and Combat:** The game continuously checks for collisions between elements.
    *   If two elements of different types collide, the game logic determines the winner.
    *   The defeated element is "killed" (deactivated) and a new element of the winner's type is spawned in its place.
    *   If two elements of the same type collide, they simply bounce off each other by choosing new random directions.
4.  **Display:** The screen is updated every frame to show the current positions of all elements, the scoreboard, and the killfeed.

## Installation and Usage

To run this simulation on your local machine, follow these steps.

### Prerequisites

*   Python 3.x
*   pip (Python package installer)

### 1. Clone the Repository

```bash
git clone https://github.com/liamarguedas/Rock-Paper-Scissors-Battle-Royale.git
cd Rock-Paper-Scissors-Battle-Royale
```

### 2. Install Dependencies

This project relies on the Pygame library.

```bash
pip install pygame
```

### 3. Run the Simulation

Execute the `main.py` script to start the battle royale.

```bash
python main.py
```

## Configuration

You can customize the simulation by modifying the constants at the top of the `main.py` file:

*   `N_ELEMENTS`: The initial number of elements for each type (Rock, Paper, and Scissor).
*   `FPS`: The frame rate of the simulation.
*   `WIDTH`, `HEIGHT`: The dimensions of the game window.
*   `MOVE_SPEED`: The speed at which the elements move across the screen (located inside the `move_pieces` function).
