import pygame
from board import Board
from ui import UIHandler

SCREEN_WIDTH = 800
SCREEN_HEIGHT = 800
SQUARE_SIZE = SCREEN_WIDTH // 8

def main():
    """
    Main game loop and initialization (Phase 2 & 4 execution).
    """
    pygame.init()

    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    pygame.display.set_caption("Pygame Chess (Phase 4 Complete)")

    # Game State
    game_board = Board().create_board()
    ui = UIHandler(screen, SQUARE_SIZE)

    # Game interaction state
    selected_pos = None
    valid_moves = []
    game_active = True
    game_result = None
    
    running = True
    clock = pygame.time.Clock()

    print("Game Loop Started. Click to select a piece. Click on a target square to move.")
    
    while running:
        # If the game is over, we only handle QUIT event and don't loop the game logic
        if game_result:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False
                    break
            # Keep rendering the final state
            continue


        # --- 1. Event Handling ---
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            
            if event.type == pygame.MOUSEBUTTONDOWN:
                mouse_x, mouse_y = event.pos
                # Convert pixel coordinates to board coordinates (row, col)
                col = mouse_x // SQUARE_SIZE
                row = mouse_y // SQUARE_SIZE
                
                if not game_board.is_valid_coordinate(row, col):
                    continue

                current_click_pos = (row, col)

                if selected_pos:
                    # CASE 2: Attempting to move a selected piece
                    if current_click_pos in valid_moves:
                        start_pos = selected_pos
                        end_pos = current_click_pos
                        
                        # Attempt the move
                        move_successful = game_board.make_move(start_pos, end_pos)
                        
                        if move_successful:
                            # Move successful, reset selection for the next turn
                            selected_pos = None
                            valid_moves = []
                            
                            # --- Phase 4: Check Termination ---
                            # Check for game end condition after the move
                            # The board's turn is now the NEXT player's turn (the opponent)
                            end_player_color = game_board.turn 
                            game_result = game_board.is_game_over(end_player_color)
                            
                            if game_result:
                                if game_result == 'checkmate':
                                    print(f"Game Over! {game_board.turn} wins by checkmate.")
                                else: # Stalemate
                                    print("Game Over! Draw by stalemate.")
                                
                        else:
                            # Move failed (e.g., King safety violation), reset selection
                            selected_pos = None
                            valid_moves = []
                            
                    elif game_board.get_piece_at(row, col) and game_board.get_piece_at(row, col).color == game_board.get_piece_at(*selected_pos).color:
                        # Clicked friendly piece while one was selected (change selection)
                        selected_pos = current_click_pos
                        
                        # Recalculate valid moves for the newly selected piece
                        piece = game_board.get_piece_at(*selected_pos)
                        valid_moves = piece.get_valid_moves(game_board, selected_pos)
                    else:
                        # Clicked outside valid move area, deselect
                        selected_pos = None
                        valid_moves = []
                
                else:
                    # CASE 1: No piece selected, attempt to select
                    piece = game_board.get_piece_at(row, col)
                    if piece and piece.color == game_board.turn: 
                        selected_pos = current_click_pos
                        
                        # Calculate valid moves for the selected piece
                        valid_moves = piece.get_valid_moves(game_board, selected_pos)


        # --- 2. Update Game State (Logic) ---
        
        # --- 3. Rendering (UI) ---
        screen.fill((50, 50, 50)) # Dark background
        
        # Draw the board, highlighting selection and valid moves
        ui.draw_board(game_board, selected_pos, valid_moves)
        
        pygame.display.flip()
        
        # Manage framerate
        clock.tick(60)

    pygame.quit()
    print("Game exited cleanly.")

if __name__ == "__main__":
    main()