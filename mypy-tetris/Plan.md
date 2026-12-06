
# Tetris Game Development Plan (Python & Pygame)

## 1. Project Setup and Dependencies
- **Objective:** Establish the basic environment and initialize Pygame.
- **Action:** Create a virtual environment and install `pygame`.
- **Structure:** Define the project file structure (e.g., `main.py`, `game_logic.py`, `constants.py`).
- **Initialization:** Initialize Pygame, set screen dimensions, set the game clock (FPS).

## 2. Game Constants and Data Structures
- **Objective:** Define all static elements of the game.
- **Constants:** Define grid size (e.g., 10 columns x 20 rows), block size (e.g., 30x30 pixels), colors, and spawn coordinates.
- **Piece Definition:** Define the 7 Tetriminos (I, O, T, S, Z, J, L). Each piece needs a set of coordinates representing its possible rotations.
- **Grid Representation:** Implement a 2D array (the game board) to store the current state of blocks (e.g., 0 for empty, 1-7 for filled blocks/colors).

## 3. Game Entity (Tetrimino) Class
- **Objective:** Implement the movable, rotatable block entity.
- **Attributes:** Piece type, current rotation index, current (x, y) grid position, and color.
- **Methods:**
    - `rotate()`: Changes the rotation index, ensuring valid rotation logic.
    - `get_shape()`: Returns the block coordinates for the current rotation.
    - `is_valid_move(new_x, new_y)`: Checks for collisions (wall collision, floor collision, collision with existing blocks).

## 4. Core Game Loop and Mechanics
- **Objective:** Manage the flow of time, input, and state changes.
- **Game Loop:** Implement the main `while running:` loop.
    1.  Handle Events (Quitting, Key Presses).
    2.  Update Game State (Move pieces, check for line clears).
    3.  Draw Graphics (Board, current piece, score, next piece).
    4.  Maintain Frame Rate (Clock tick).

- **Movement Logic:**
    - Implement horizontal movement (`move_left`, `move_right`) using `is_valid_move`.
    - Implement soft and hard drops (controlled descent over time).

- **Collision Detection:**
    - Check if the piece at its next proposed position overlaps with the boundaries or any blocks already fixed on the grid.

- **Piece Locking (Falling Logic):**
    - When a piece cannot move down further (i.e., `is_valid_move` returns false for a downward step), lock the piece:
        - Merge the piece's shape into the main grid array.
        - Spawn a new piece.

## 5. Scoring and Line Clearing
- **Objective:** Implement the game progression mechanisms.
- **Line Check:** After a piece locks, iterate through the grid rows. If a row is completely full:
    - Clear the row (remove it).
    - Shift all rows above it down one position.
    - Update score based on the number of lines cleared (e.g., Single, Double, Triple, Tetris).
- **Game Over:** Implement a check: if a new piece spawns and immediately collides with an existing block, the game ends.

## 6. User Interface (UI) and Polish
- **Objective:** Provide visual feedback and enhance the user experience.
- **Rendering:** Draw the fixed grid lines, the background, and the currently locked blocks on the grid.
- **Display:** Display the current score, level, and the "Next Piece" preview.
- **Sound (Optional):** Integrate Pygame mixer for block drop sounds, line clears, and game over.
- **Refinements:** Implement anti-ghosting (showing where the piece will land) and increasing game speed based on level progression.

## 7. Implementation Milestones (Checklist)
- [ ] Setup Pygame window and main loop.
- [ ] Define grid and piece shapes.
- [ ] Implement piece movement and basic collision detection.
- [ ] Implement piece locking and grid updating.
- [ ] Implement line clearing and scoring.
- [ ] Implement game over condition.
- [ ] Refine UI/UX and add sounds.
