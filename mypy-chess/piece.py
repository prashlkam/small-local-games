from abc import ABC, abstractmethod
from board import Board # Import Board to allow pieces to check state

class Piece(ABC):
    """
    Abstract base class for all chess pieces.
    """
    def __init__(self, color, row, col):
        self.color = color  # 'White' or 'Black'
        self.row = row
        self.col = col

    @abstractmethod
    def get_valid_moves(self, board: Board, current_pos):
        """
        Returns a list of all legal destination squares (row, col)
        for this piece, respecting its movement rules, including special rules.
        """
        pass

    def __repr__(self):
        return f"{self.__class__.__name__}({self.color[0]}{self.row},{self.col})"


class Pawn(Piece):
    """
    Represents a Pawn piece.
    """
    def get_valid_moves(self, board: Board, current_pos):
        """
        Basic Pawn movement, including initial 2-step push and En Passant capture.
        """
        possible_moves = []
        direction = -1 if self.color == 'White' else 1
        start_row = 6 if self.color == 'White' else 1

        # 1 step forward
        r1, c1 = self.row + direction, self.col
        if board.is_valid_coordinate(r1, c1) and board.get_piece_at(r1, c1) is None:
            possible_moves.append((r1, c1))
            
            # 2 steps forward from start rank
            if self.row == start_row:
                r2, c2 = self.row + 2 * direction, self.col
                if board.is_valid_coordinate(r2, c2) and board.get_piece_at(r2, c2) is None:
                    possible_moves.append((r2, c2))

        # Diagonal captures (standard)
        for dc in [-1, 1]:
            r_capture, c_capture = self.row + direction, self.col + dc
            if board.is_valid_coordinate(r_capture, c_capture):
                target = board.get_piece_at(r_capture, c_capture)
                # Capture if there is a piece, and it is an opponent's piece
                if target and target.color != self.color:
                    possible_moves.append((r_capture, c_capture))
        
        # EN PASSANT CAPTURE
        if board.en_passant_target:
            ep_r, ep_c = board.en_passant_target
            # Check if the target is one square diagonally forward from the pawn
            if abs(ep_c - self.col) == 1 and self.row + direction == ep_r:
                possible_moves.append((ep_r, ep_c))
                    
        return possible_moves


class Rook(Piece):
    """
    Represents a Rook piece.
    """
    def get_valid_moves(self, board: Board, current_pos):
        """
        Basic Rook movement: horizontal and vertical, respecting path blocking.
        """
        r, c = self.row, self.col
        moves = []
        
        # Directions: (dr, dc)
        directions = [(0, 1), (0, -1), (1, 0), (-1, 0)]
        
        for dr, dc in directions:
            for i in range(1, 8):
                nr, nc = r + dr * i, c + dc * i
                
                if not board.is_valid_coordinate(nr, nc):
                    break 

                target = board.get_piece_at(nr, nc)

                if target is None:
                    # Empty square, continue slide
                    moves.append((nr, nc))
                elif target.color != self.color:
                    # Opponent piece, valid capture, stop sliding
                    moves.append((nr, nc))
                    break
                else:
                    # Own piece blocking, stop sliding
                    break
        
        return moves


class Knight(Piece):
    """
    Represents a Knight piece.
    """
    def get_valid_moves(self, board: Board, current_pos):
        """
        Basic Knight movement (L-shape).
        """
        r, c = self.row, self.col
        possible_moves = []
        # Possible L-shaped moves (dr, dc)
        knight_moves = [
            (2, 1), (2, -1), (-2, 1), (-2, -1),
            (1, 2), (1, -2), (-1, 2), (-1, -2)
        ]

        for dr, dc in knight_moves:
            nr, nc = r + dr, c + dc
            
            if board.is_valid_coordinate(nr, nc):
                target = board.get_piece_at(nr, nc)
                # Check if the square is empty or holds an opponent
                if target is None or target.color != self.color:
                    possible_moves.append((nr, nc))
        
        return possible_moves


class Bishop(Piece):
    """
    Represents a Bishop piece.
    """
    def get_valid_moves(self, board: Board, current_pos):
        """
        Basic Bishop movement: diagonal, respecting path blocking.
        """
        r, c = self.row, self.col
        moves = []
        
        # Directions: (dr, dc) for diagonal movement
        directions = [(1, 1), (1, -1), (-1, 1), (-1, -1)]
        
        for dr, dc in directions:
            for i in range(1, 8):
                nr, nc = r + dr * i, c + dc * i
                
                if not board.is_valid_coordinate(nr, nc):
                    break 

                target = board.get_piece_at(nr, nc)

                if target is None:
                    # Empty square, continue slide
                    moves.append((nr, nc))
                elif target.color != self.color:
                    # Opponent piece, valid capture, stop sliding
                    moves.append((nr, nc))
                    break
                else:
                    # Own piece blocking, stop sliding
                    break
        
        return moves


class Queen(Piece):
    """
    Represents a Queen piece (combines Rook and Bishop movement).
    """
    def get_valid_moves(self, board: Board, current_pos):
        """
        Combines Rook and Bishop movement.
        """
        rook_moves = Rook(self.color, self.row, self.col).get_valid_moves(board, (self.row, self.col))
        bishop_moves = Bishop(self.color, self.row, self.col).get_valid_moves(board, (self.row, self.col))
        return rook_moves + bishop_moves


class King(Piece):
    """
    Represents the King piece.
    """
    def get_valid_moves(self, board: Board, current_pos):
        """
        Basic King movement (one square in any direction), including Castling checks.
        """
        r, c = self.row, self.col
        possible_moves = []
        
        # 1. Standard King Moves
        king_moves = [
            (1, 0), (-1, 0), (0, 1), (0, -1),
            (1, 1), (1, -1), (-1, 1), (-1, -1)
        ]

        for dr, dc in king_moves:
            nr, nc = r + dr, c + dc
            
            if board.is_valid_coordinate(nr, nc):
                target = board.get_piece_at(nr, nc)
                # Check if the square is empty or holds an opponent
                if target is None or target.color != self.color:
                    # Add move only if it is NOT attacked (i.e., it is a safe square)
                    # NOTE: This is a simplified check, proper implementation requires checking the board *after* the move.
                    # Here we rely on the Board's make_move logic to perform the final safety check.
                    possible_moves.append((nr, nc))
        
        # 2. Castling Logic (King moves to specific columns)
        if self.color == 'White':
            # Kingside (short) castling: To g1 (r=7, c=4 -> r=7, c=6)
            if board.castling_rights['wK'] and c == 4 and r == 7:
                # Check if path is clear (f1 and g1) and king is not in check
                # Simplified check: path clear requires checking f1 and g1 squares
                if board.get_piece_at(7, 5) is None and board.get_piece_at(7, 6) is None:
                    # The actual safety check (King cannot be in check, and squares must not be attacked)
                    # This requires checking the king's safety *after* the castling move, which is handled by Board.make_move
                    possible_moves.append((7, 6))
                
            # Queenside (long) castling: To c1 (r=7, c=4 -> r=7, c=2)
            if board.castling_rights['wQ'] and c == 4 and r == 7:
                 # Simplified check: path clear requires checking d1, c1, b1
                if board.get_piece_at(7, 3) is None and board.get_piece_at(7, 2) is None:
                    possible_moves.append((7, 2))
        
        elif self.color == 'Black':
            # Kingside (short) castling: To g8 (r=0, c=4 -> r=0, c=6)
            if board.castling_rights['bK'] and c == 4 and r == 0:
                 # Simplified check: path clear requires checking f8 and g8
                if board.get_piece_at(0, 5) is None and board.get_piece_at(0, 6) is None:
                    possible_moves.append((0, 6))
                
            # Queenside (long) castling: To c8 (r=0, c=4 -> r=0, c=2)
            if board.castling_rights['bQ'] and c == 4 and r == 0:
                # Simplified check: path clear requires checking d8, c8, b8
                if board.get_piece_at(0, 3) is None and board.get_piece_at(0, 2) is None:
                    possible_moves.append((0, 2))
        
        return possible_moves

if __name__ == '__main__':
    # Simple test for abstract piece
    pawn = Pawn('White', 0, 0)
    print(pawn)