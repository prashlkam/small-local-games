# Project Plan: Chess Game using Python and Pygame

## 1. Project Goals
*   Develop a functional, two-player chess game.
*   Implement core chess rules (movement, captures, castling, en passant, promotion).
*   Use Pygame for all graphical rendering and event handling.
*   Maintain clear separation between game logic (backend) and rendering (frontend).

## 2. Prerequisites and Setup
*   Ensure Python 3.x is installed.
*   Install Pygame: `pip install pygame`.
*   Establish a project structure:
    *   `main.py`: Main game loop and initialization.
    *   `board.py`: Handles board state, coordinates, and move validation.
    *   `piece.py`: Defines Piece classes (Pawn, Rook, Knight, etc.) and their specific movement logic.
    *   `ui.py`: Handles Pygame drawing, input, and display logic.

## 3. Core Data Structures
### A. Board Representation (`board.py`)
*   A 2D array or list of lists (8x8) to represent the chessboard.
*   Each cell will store a reference to a Piece object or `None`.
*   Functions needed:
    *   `create_board()`: Initializes the standard starting position.
    *   `get_piece_at(row, col)`: Retrieves the piece at a coordinate.
    *   `is_valid_coordinate(row, col)`: Checks boundary constraints.
    *   `make_move(start_pos, end_pos)`: Executes a move and updates the board state.

### B. Piece Representation (`piece.py`)
*   Abstract base class `Piece`.
*   Concrete classes: `Pawn`, `Rook`, `Knight`, `Bishop`, `Queen`, `King`.
*   Each piece must have:
    *   Color (White/Black).
    *   Coordinates (row, col).
    *   `get_valid_moves(board, current_pos)`: Returns a list of all legal destination squares for that piece, respecting its movement rules.

## 4. Game Logic Implementation (The Rules Engine)
*   **Movement Validation:** Implement specific move logic for each piece (e.g., Rook moves horizontally/vertically).
*   **Legal Move Filtering:** All potential moves must be validated against:
    *   Board boundaries.
    *   Occupied squares (cannot capture own pieces).
    *   Path blocking (e.g., Bishop/Rook movement).
*   **Advanced Rules:**
    *   *Check/Checkmate:* Logic to determine if the King is currently under attack. If so, the move is illegal.
    *   *Castling:* Special move logic implementation.
    *   *En Passant:* Specific handling for pawn capture immediately after double pawn movement.
    *   *Pawn Promotion:* Handling a pawn reaching the last rank.
*   **Turn Management:** Keep track of whose turn it is (White/Black).

## 5. User Interface (Pygame)
*   **Initialization (`main.py`):** Initialize Pygame, set screen dimensions (e.g., 8 squares x 8 squares), and define colors.
*   **Drawing (`ui.py`):**
    *   Draw the chessboard squares (alternating colors).
    *   Draw the pieces (represented by images or simple shapes).
*   **Input Handling (`main.py`):**
    *   Listen for mouse clicks (click 1 for selection, click 2 for target).
    *   Visually highlight selected pieces and valid target squares.
*   **Game Loop:**
    *   Event handling (keyboard/mouse).
    *   Update game state (logic).
    *   Redraw screen (rendering).
    *   Manage framerate (`pygame.time.Clock()`).

## 6. Development Stages (Iterative Build)
1.  **Phase 1: Board & Pieces (Basic)**: Implement the 8x8 board structure and the basic movement for all pieces *without* checking checkmate. Only allow simple piece movement and capturing.
2.  **Phase 2: Rendering & Interaction (Visual)**: Integrate Pygame. Draw the board and pieces. Implement selection and basic click-to-move functionality.
3.  **Phase 3: Core Rules (Critical)**: Implement the Check/Checkmate detection, Castling, and En Passant logic. This requires careful integration with the move validation.
4.  **Phase 4: Polish & Refinement:** Add UI improvements (e.g., move notifications, win/draw state display) and error handling.

## 7. Verification
*   Test all piece movements against the board state.
*   Verify that no move places or leaves the King in check.
*   Ensure the game correctly terminates on checkmate or stalemate.