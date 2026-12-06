import pygame
from board import Board

class UIHandler:
    """
    Handles Pygame drawing, input, and display logic.
    """
    def __init__(self, screen, square_size):
        self.screen = screen
        self.square_size = square_size
        self.white = (255, 255, 255)
        self.black = (100, 100, 100)
        self.highlight_color = (0, 255, 0, 128) # Semi-transparent green for valid moves

    def draw_board(self, game_board: Board, selected_pos: tuple = None, valid_moves: list = None):
        """
        Draws the chessboard squares and highlights selected/valid areas.
        """
        for row in range(8):
            for col in range(8):
                # Draw the square
                color = self.white if (row + col) % 2 == 0 else self.black
                pygame.draw.rect(self.screen, color, (col * self.square_size, row * self.square_size, self.square_size, self.square_size))
                
                # Draw selection highlight
                if selected_pos == (row, col):
                    # Red border around selected piece/square
                    pygame.draw.rect(self.screen, (255, 0, 0), (col * self.square_size, row * self.square_size, self.square_size, self.square_size), 3)

                # Draw valid moves highlight
                if valid_moves and (row, col) in valid_moves:
                    center_x = col * self.square_size + self.square_size // 2
                    center_y = row * self.square_size + self.square_size // 2
                    # Draw a circle for possible moves
                    pygame.draw.circle(self.screen, self.highlight_color, (center_x, center_y), self.square_size // 4)


        # Draw pieces
        for row in range(8):
            for col in range(8):
                piece = game_board.get_piece_at(row, col)
                if piece:
                    self.draw_piece(piece, row, col)
             
    def draw_piece(self, piece, row, col):
        """
        Draws a piece using a simple colored circle representation.
        """
        center_x = col * self.square_size + self.square_size // 2
        center_y = row * self.square_size + self.square_size // 2
        radius = self.square_size // 2 - 10
        
        # Assign color/shape based on piece type (simplified visual identity)
        color = (255, 255, 255) if piece.color == 'White' else (0, 0, 0)
        
        # Simple visual differentiation by size/outline for type
        if piece.__class__.__name__ == 'Pawn':
            # Pawn shape (simulated by small circle)
            pygame.draw.circle(self.screen, color, (center_x, center_y), radius - 5)
        elif piece.__class__.__name__ == 'King':
            # King shape (simulated by slightly larger circle)
            pygame.draw.circle(self.screen, color, (center_x, center_y), radius)
        elif piece.__class__.__name__ == 'Rook':
            # Rook shape (simulated by square)
            pygame.draw.rect(self.screen, color, (center_x - radius, center_y - radius, 2*radius, 2*radius))
        elif piece.__class__.__name__ == 'Queen':
            # Queen shape (simulated by square)
            pygame.draw.rect(self.screen, color, (center_x - radius, center_y - radius, 2*radius, 2*radius))
        else:
            # Default for Knight/Bishop
            pygame.draw.circle(self.screen, color, (center_x, center_y), radius)


if __name__ == '__main__':
    # Example usage if running standalone (requires Pygame setup)
    print("UIHandler module ready.")