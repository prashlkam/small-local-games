from piece import Pawn, Rook, Knight, Bishop, Queen, King

class Board:
    """
    Manages the state and structure of the 8x8 chessboard.
    """
    def __init__(self):
        self.board = [[None for _ in range(8)] for _ in range(8)]
        self.piece_map = {
            'P': Pawn, 'R': Rook, 'N': Knight, 'B': Bishop, 'Q': Queen, 'K': King
        }
        
        # --- Phase 3 State Tracking ---
        self.turn = 'White' # White always starts
        self.castling_rights = {
            'wK': True, 'wQ': True, 'bK': True, 'bQ': True
        }
        self.en_passant_target = None # (row, col) of the square to target for en passant pawn capture
        # --------------------------------
        
        self._initialize_board()

    def _initialize_board(self):
        """Sets up the standard starting position."""
        # Setup Black Pieces (Row 0 and 1)
        # Ranks 0, 1
        self.board[0][0] = Rook('Black', 0, 0)
        self.board[0][1] = Knight('Black', 0, 1)
        self.board[0][2] = Bishop('Black', 0, 2)
        self.board[0][3] = Queen('Black', 0, 3)
        self.board[0][4] = King('Black', 0, 4)
        self.board[0][5] = Bishop('Black', 0, 5)
        self.board[0][6] = Knight('Black', 0, 6)
        self.board[0][7] = Rook('Black', 0, 7)
        
        for col in range(8):
            self.board[1][col] = Pawn('Black', 1, col)

        # Setup White Pieces (Row 7 and 6)
        # Ranks 7, 6
        self.board[7][0] = Rook('White', 7, 0)
        self.board[7][1] = Knight('White', 7, 1)
        self.board[7][2] = Bishop('White', 7, 2)
        self.board[7][3] = Queen('White', 7, 3)
        self.board[7][4] = King('White', 7, 4)
        self.board[7][5] = Bishop('White', 7, 5)
        self.board[7][6] = Knight('White', 7, 6)
        self.board[7][7] = Rook('White', 7, 7)
        
        for col in range(8):
            self.board[6][col] = Pawn('White', 6, col)

    def get_piece_at(self, row, col):
        """Retrieves the piece at a coordinate (row, col)."""
        if self.is_valid_coordinate(row, col):
            return self.board[row][col]
        return None

    def is_valid_coordinate(self, row, col):
        """Checks if the coordinate is within the 8x8 boundaries."""
        return 0 <= row < 8 and 0 <= col < 8
    
    def get_king_position(self, color):
        """Finds the (row, col) position of the King of the specified color."""
        for r in range(8):
            for c in range(8):
                piece = self.get_piece_at(r, c)
                if piece and piece.__class__.__name__ == 'King' and piece.color == color:
                    return (r, c)
        return None # Should not happen in a valid game state

    def is_square_attacked(self, target_row, target_col, attacking_color):
        """
        Checks if a specific square is attacked by any piece of the attacking_color.
        """
        target_pos = (target_row, target_col)
        
        for r in range(8):
            for c in range(8):
                piece = self.get_piece_at(r, c)
                if piece and piece.color == attacking_color:
                    valid_moves = piece.get_valid_moves(self, (r, c))
                    if target_pos in valid_moves:
                        return True
        return False

    def is_king_in_check(self, color):
        """
        Checks if the King of the specified color is currently under attack.
        """
        king_pos = self.get_king_position(color)
        if king_pos is None:
            return False 
        
        king_r, king_c = king_pos
        opponent_color = 'Black' if color == 'White' else 'White'
        
        return self.is_square_attacked(king_r, king_c, opponent_color)

    def create_board(self):
        """Returns a newly initialized Board instance."""
        return Board()

    def end_turn(self):
        """
        Swaps turn and resets en passant target if necessary.
        """
        self.turn = 'Black' if self.turn == 'White' else 'White'
        self.en_passant_target = None

    def make_move(self, start_pos, end_pos):
        """
        Executes a move and updates the board state.
        Returns True if move was valid (and non-illegal), False otherwise.
        start_pos and end_pos are (row, col) tuples.
        """
        start_r, start_c = start_pos
        end_r, end_c = end_pos
        
        piece = self.get_piece_at(start_r, start_c)
        target_piece = self.get_piece_at(end_r, end_c)

        if piece is None:
            print("Error: No piece at start position.")
            return False
        
        # Check if target is friendly
        if target_piece and target_piece.color == piece.color:
            print("Error: Cannot capture own piece.")
            return False

        # Determine if the move is valid based on piece movement rules
        valid_moves = piece.get_valid_moves(self, (start_r, start_c))
        
        if end_pos not in valid_moves:
            print(f"Error: Invalid move for {piece.__class__.__name__}. Target {end_pos} is not in valid moves.")
            return False

        # --- TEMPORARY MOVE EXECUTION FOR CHECK VALIDATION ---
        original_piece = self.get_piece_at(end_r, end_c)
        
        # Apply move temporarily
        self.board[end_r][end_c] = piece
        self.board[start_r][start_c] = None
        
        move_was_safe = True
        
        # Check for check (Phase 3 Critical)
        if self.is_king_in_check(piece.color):
            move_was_safe = False
            print("Illegal Move: The move puts or leaves your King in check.")

        # Rollback if illegal
        if not move_was_safe:
            self.board[start_r][start_c] = piece
            self.board[end_r][end_c] = original_piece
            return False
        
        # --- LOGIC FOR EN PASSANT AND CASTLING UPDATE (Phase 3) ---
        # This is where complex logic for E.P. and Castling updates should go.
        # If Pawn moves two squares, set self.en_passant_target.
        if piece.__class__.__name__ == 'Pawn' and abs(start_r - end_r) == 2:
            # Set en passant target square for the opposing pawn
            ep_r = (start_r + end_r) // 2
            ep_c = start_c
            self.en_passant_target = (ep_r, ep_c)
            print(f"En passant target set at {self.en_passant_target}")
        else:
            # Standard move or capture
            self.en_passant_target = None
            
        # --- COMMIT MOVE AND UPDATE STATE ---
        # (Commit move - state is already temporarily updated above)
        
        # Update Castling rights (simplified placeholder)
        if piece.__class__.__name__ == 'Rook':
            # If a rook moves, it loses its ability to castle
            # This logic needs refinement for actual castling moves
            if piece.color == 'White' and (start_c == 0 or start_c == 7):
                self.castling_rights['wQ'] = False
                self.castling_rights['wK'] = False
            if piece.color == 'Black' and (start_c == 0 or start_c == 7):
                self.castling_rights['bQ'] = False
                self.castling_rights['bK'] = False

        # End turn and flip turn
        self.end_turn()
        
        return True

# For now, let's add a simple verification test
if __name__ == '__main__':
    board = Board().create_board()
    print("Board initialized.")
    print(f"Is (0, 0) valid? {board.is_valid_coordinate(0, 0)}")
    print(f"Piece at (0, 0): {board.get_piece_at(0, 0)}")