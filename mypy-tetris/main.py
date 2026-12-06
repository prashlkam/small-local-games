
import pygame
import sys
import random
import os

# --- Constants (Integrated from constants.py) ---
GRID_WIDTH = 10
GRID_HEIGHT = 20
BLOCK_SIZE = 30

# Colors (R, G, B)
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
GRAY = (128, 128, 128)
DARK_BLUE = (10, 10, 30)
SIDEBAR_BG = (30, 30, 50)

# Tetrimino shapes and colors
I_SHAPE = [
    [(0, 0), (1, 0), (2, 0), (3, 0)],
    [(0, 0), (0, 1), (0, 2), (0, 3)]
]
I_COLOR = (0, 255, 255)

O_SHAPE = [
    [(0, 0), (1, 0), (0, 1), (1, 1)]
]
O_COLOR = (255, 255, 0)

T_SHAPE = [
    [(0, 0), (1, 0), (2, 0), (1, 1)],
    [(0, 0), (1, 0), (2, 0), (1, -1)],
    [(0, 0), (1, 0), (2, 0), (1, 1)],
    [(0, 0), (0, 1), (0, 2), (1, 1)]
]
T_COLOR = (128, 0, 128)

S_SHAPE = [
    [(0, 0), (1, 0), (0, 1), (1, 1)],
    [(0, 0), (0, 1), (1, 1), (1, 2)]
]
S_COLOR = (0, 255, 0)

Z_SHAPE = [
    [(0, 0), (1, 0), (0, 1), (1, 1)],
    [(0, 0), (0, 1), (1, 0), (1, -1)]
]
Z_COLOR = (255, 0, 0)

J_SHAPE = [
    [(0, 0), (0, 1), (1, 1), (2, 1)],
    [(0, 0), (1, 0), (1, 1), (1, 2)]
]
J_COLOR = (0, 0, 255)

L_SHAPE = [
    [(0, 0), (0, 1), (1, 1), (2, 1)],
    [(0, 0), (1, 0), (1, 1), (1, 2)]
]
L_COLOR = (255, 165, 0)


PIECES = {
    'I': {'shapes': I_SHAPE, 'color': I_COLOR},
    'O': {'shapes': O_SHAPE, 'color': O_COLOR},
    'T': {'shapes': T_SHAPE, 'color': T_COLOR},
    'S': {'shapes': S_SHAPE, 'color': S_COLOR},
    'Z': {'shapes': Z_SHAPE, 'color': Z_COLOR},
    'J': {'shapes': J_SHAPE, 'color': J_COLOR},
    'L': {'shapes': L_SHAPE, 'color': L_COLOR}
}
# ------------------------------------------------

# Initialize Pygame
pygame.init()
pygame.mixer.init()

# Load Sounds (Using placeholder names, assumes files exist in the working directory)
try:
    # Note: Actual files must be provided. These are placeholders.
    DROP_SOUND = pygame.mixer.Sound("drop.wav")
    LINE_CLEAR_SOUND = pygame.mixer.Sound("clear.wav")
    GAME_OVER_SOUND = pygame.mixer.Sound("gameover.wav")
    SOUNDS_LOADED = True
except pygame.error as e:
    print(f"Audio warning: Failed to load sound files. Sound integration disabled. Error: {e}")
    SOUNDS_LOADED = False

# Screen setup
# Total screen width = Game width + Sidebar width
SIDEBAR_WIDTH = GRID_WIDTH * BLOCK_SIZE + 100 # 100 pixels for score/next piece
SCREEN_WIDTH = GRID_WIDTH * BLOCK_SIZE + SIDEBAR_WIDTH
SCREEN_HEIGHT = GRID_HEIGHT * BLOCK_SIZE
SCREEN = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Pygame Tetris")
CLOCK = pygame.time.Clock()
FPS = 60

# Game Board Initialization (2D array: 0=empty, 1..7=filled block ID)
game_grid = [[0 for _ in range(GRID_WIDTH)] for _ in range(GRID_HEIGHT)]

# Game State Variables
SCORE = 0
LEVEL = 1
NEXT_PIECE_TYPE = None

# --- Game Entity Class ---
class Piece:
    def __init__(self, type_key):
        self.type_key = type_key
        self.piece_data = PIECES[type_key]
        self.shapes = self.piece_data['shapes']
        self.color = self.piece_data['color']
        self.rotation = 0
        self.x = GRID_WIDTH // 2 - 2
        self.y = 0

    def rotate(self):
        self.rotation = (self.rotation + 1) % len(self.shapes)

    def get_coords(self):
        return self.shapes[self.rotation]

    def is_valid_move(self, new_x, new_y):
        for dx, dy in self.get_coords():
            grid_x = new_x + dx
            grid_y = new_y + dy

            # 1. Wall/Floor collision
            if grid_x < 0 or grid_x >= GRID_WIDTH or grid_y >= GRID_HEIGHT:
                return False
            # Check above the visible grid area (y < 0 is okay, usually)
            if grid_y < 0:
                continue

            # 2. Block collision with existing pieces
            if game_grid[grid_y][grid_x] != 0:
                return False
        return True

# --- Game Logic Functions ---

def lock_piece(piece):
    global SCORE, LEVEL
    # Merge piece into grid
    for dx, dy in piece.get_coords():
        grid_x = piece.x + dx
        grid_y = piece.y + dy
        if 0 <= grid_y < GRID_HEIGHT and 0 <= grid_x < GRID_WIDTH:
            game_grid[grid_y][grid_x] = 1 # Placeholder ID
    
    # Check for line clears and update score/level
    lines_cleared = clear_lines()
    
    # Scoring: Simple Tetris scoring (100/200/300/400 per line)
    score_points = [100, 200, 300, 400]
    SCORE += sum(score_points[i-1] * (2**(LEVEL-1)) for i in range(lines_cleared))
    
    # Level progression every 10 lines cleared (approximation)
    new_level = (SCORE // 1000) + 1
    if new_level > LEVEL:
        LEVEL = new_level
        print(f"Level increased to {LEVEL}")
    
    # Play sound for locking piece
    if SOUNDS_LOADED:
        DROP_SOUND.play()

def clear_lines():
    global SCORE
    new_grid = []
    lines_cleared = 0
    for row in game_grid:
        if 0 in row:
            new_grid.append(row)
        else:
            lines_cleared += 1
    
    # Shift full rows to the bottom
    for _ in range(lines_cleared):
        new_grid.insert(0, [0 for _ in range(GRID_WIDTH)])
        
    # Replace the grid
    for i in range(len(new_grid)):
        game_grid[i] = new_grid[i]
    
    # Play sound for line clear
    if lines_cleared > 0 and SOUNDS_LOADED:
        LINE_CLEAR_SOUND.play()
        
    return lines_cleared

def spawn_new_piece():
    global NEXT_PIECE_TYPE
    
    piece_keys = list(PIECES.keys())
    
    if NEXT_PIECE_TYPE is None:
        NEXT_PIECE_TYPE = random.choice(piece_keys)
        
    next_piece_to_hold = random.choice(piece_keys)
    current_piece_type = NEXT_PIECE_TYPE
    NEXT_PIECE_TYPE = next_piece_to_hold
    
    return Piece(current_piece_type)

def check_game_over(piece):
    return not piece.is_valid_move(piece.x, piece.y)

# --- Drawing Functions ---

def draw_grid_and_blocks():
    SCREEN.fill(DARK_BLUE) # Dark background
    for y in range(GRID_HEIGHT):
        for x in range(GRID_WIDTH):
            if game_grid[y][x] != 0:
                # Draw fixed block (using generic fixed block color)
                pygame.draw.rect(SCREEN, (150, 150, 150), 
                                 (x * BLOCK_SIZE, y * BLOCK_SIZE, BLOCK_SIZE, BLOCK_SIZE))
            else:
                # Draw grid lines
                pygame.draw.rect(SCREEN, (50, 50, 70), 
                                 (x * BLOCK_SIZE, y * BLOCK_SIZE, BLOCK_SIZE, BLOCK_SIZE), 1)

def draw_piece(piece):
    # Draw the current falling piece
    for dx, dy in piece.get_coords():
        grid_x = piece.x + dx
        grid_y = piece.y + dy
        if 0 <= grid_y < GRID_HEIGHT and 0 <= grid_x < GRID_WIDTH:
             pygame.draw.rect(SCREEN, piece.color, 
                              (grid_x * BLOCK_SIZE, grid_y * BLOCK_SIZE, BLOCK_SIZE, BLOCK_SIZE))

def draw_sidebar():
    # Draw sidebar background
    sidebar_x = GRID_WIDTH * BLOCK_SIZE
    pygame.draw.rect(SCREEN, SIDEBAR_BG, (sidebar_x, 0, 100, SCREEN_HEIGHT))

    # Font setup (Robust handling for environment issues)
    font = None
    try:
        font = pygame.font.Font(None, 36)
    except pygame.error:
        pass # Keep font=None if initialization fails

    # Display Score
    score_text = f"SCORE: {SCORE}"
    score_surface = font.render(score_text, True, WHITE) if font else score_text
    SCREEN.blit(score_surface, (sidebar_x + 10, 20))

    # Display Level
    level_text = f"LEVEL: {LEVEL}"
    level_surface = font.render(level_text, True, WHITE) if font else level_text
    SCREEN.blit(level_surface, (sidebar_x + 10, 60))

    # Display Next Piece
    if NEXT_PIECE_TYPE:
        piece_data = PIECES[NEXT_PIECE_TYPE]
        next_piece_shapes = piece_data['shapes']
        
        x_start = sidebar_x + 10
        y_start = 120
        
        # Draw the potential shape in its first rotation
        for dx, dy in next_piece_shapes[0]:
            pygame.draw.rect(SCREEN, piece_data['color'], 
                             (x_start + dx * BLOCK_SIZE, y_start + dy * BLOCK_SIZE, BLOCK_SIZE, BLOCK_SIZE))


# --- Main Game Loop ---
def run_game():
    global NEXT_PIECE_TYPE
    running = True
    game_over = False
    
    # Initialize state
    NEXT_PIECE_TYPE = None
    current_piece = spawn_new_piece()
    
    # Timer for automatic dropping
    DROP_DELAY_MS = 500 # Base delay (Level 1)
    last_drop_time = pygame.time.get_ticks()

    while running:
        if game_over:
            SCREEN.fill(DARK_BLUE)
            try:
                font = pygame.font.Font(None, 74)
                text = font.render("GAME OVER", True, (255, 0, 0))
                text_rect = text.get_rect(center=(SCREEN_WIDTH/2, SCREEN_HEIGHT/2))
                SCREEN.blit(text, text_rect)
            except pygame.error:
                 pass # Font failure handled gracefully
            
            # Play game over sound
            if SOUNDS_LOADED:
                GAME_OVER_SOUND.play()
            
            pygame.display.flip()
            pygame.time.wait(3000)
            running = False
            break

        # Event Handling
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
                
            if event.type == pygame.KEYDOWN and not game_over:
                if event.key == pygame.K_LEFT:
                    if current_piece.is_valid_move(current_piece.x - 1, current_piece.y):
                        current_piece.x -= 1
                elif event.key == pygame.K_RIGHT:
                    if current_piece.is_valid_move(current_piece.x + 1, current_piece.y):
                        current_piece.x += 1
                elif event.key == pygame.K_UP:
                    current_piece.rotate()
                # Hard drop implementation
                elif event.key == pygame.K_SPACE:
                    while current_piece.is_valid_move(current_piece.x, current_piece.y + 1):
                        current_piece.y += 1
                    
                    # Lock immediately after hard drop
                    lock_piece(current_piece)
                    
                    # Spawn new piece
                    current_piece = spawn_new_piece()

                    # Check for Game Over
                    if check_game_over(current_piece):
                        game_over = True
                    break

        # Automatic Falling Logic
        now = pygame.time.get_ticks()
        
        # Dynamic Drop Delay based on Level: Faster drop rate = lower MS
        drop_delay_ms = max(100, 500 - (LEVEL * 40)) 

        if now - last_drop_time > drop_delay_ms:
            # Attempt to move down
            if current_piece.is_valid_move(current_piece.x, current_piece.y + 1):
                current_piece.y += 1
            else:
                # Piece locked
                lock_piece(current_piece)
                
                # Spawn new piece
                current_piece = spawn_new_piece()

                # Check for Game Over
                if check_game_over(current_piece):
                    game_over = True
            
            last_drop_time = now

        # Drawing Phase
        draw_grid_and_blocks()
        draw_piece(current_piece)
        draw_sidebar()
        
        pygame.display.flip()
        CLOCK.tick(FPS)

    pygame.quit()
    sys.exit()

if __name__ == "__main__":
    try:
        run_game()
    except Exception as e:
        print(f"Execution failed: {e}")
        pygame.quit()
        sys.exit()