import numpy as np

"Horizontal Value"
h_value = lambda char, sub: int((chr(ord(char) - sub))) - 1


class Board:
    """
    White:
        Pawn = 1
        Knight = 3
        Bishop = 5
        Rook = 7
        Queen = 9
        King = 11
    Black:
        Pawn = 2
        Knight = 4
        Bishop = 6
        Rook = 8
        Queen = 10
        King = 12
    """

    def __init__(self):
        self.board = np.zeros((8, 8))
        self.board[1::2, ::2] = 1
        self.board[::2, 1::2] = 1

        "Black = 0, White = 1"
        self.to_move = 0

    def __str__(self):
        board_string = ""
        for line in self.board:
            board_string += "   ".join(str(piece) for piece in line) + "\n"
        return board_string

    def setup(self):
        """Initialize the board with pieces in their starting positions"""
        self.board = [[0] * 8 for _ in range(8)]

        # White pieces (bottom rank)
        self.board[7] = [
            7,
            3,
            5,
            9,
            11,
            5,
            3,
            7,
        ]  # Rook, Knight, Bishop, Queen, King, Bishop, Knight, Rook
        self.board[6] = [1] * 8  # Pawns

        # Black pieces (top rank)
        self.board[0] = [
            8,
            4,
            6,
            10,
            12,
            6,
            4,
            8,
        ]  # Rook, Knight, Bishop, Queen, King, Bishop, Knight, Rook
        self.board[1] = [2] * 8  # Pawns

        # Set white to move first
        self.to_move = 1

    """
        Assumes that function is called with the notation: startposEndpos
            e.g. e4e5 - moves piece from e4 to e5 if it can.
    """

    def move(self, notation: str):
        "Get Integer Representations of Command sent. 48 is the ASCII separation between a and 1"
        subtract = 48 if notation[0] in "abcdefgh" else 16

        horizontal_start = h_value(notation[0], subtract)
        vertical_start = 8 - int(notation[1])
        horizontal_end = h_value(notation[2], subtract)
        vertical_end = 8 - int(notation[3])

        "If move is not valid, return, otherwise continue."
        if not self.move_validity(
            [vertical_start, horizontal_start], [vertical_end, horizontal_end]
        ):
            return 0

        "Move piece"
        taken = 0
        if self.board[vertical_end][horizontal_end]:
            taken = self.board[vertical_end][horizontal_end]
        self.board[vertical_end][horizontal_end] = self.board[vertical_start][
            horizontal_start
        ]
        self.board[vertical_start][horizontal_start] = 0

        print(
            " ".join(
                str(pos)
                for pos in [
                    horizontal_start,
                    vertical_start,
                    horizontal_end,
                    vertical_end,
                ]
            )
        )

        # Switch turns
        self.switch_turn()

        "Return the piece that was taken if it was, otherwise return that the operation was a success(100)"
        return taken if taken else 100

    def switch_turn(self):
        """Switch the turn from white to black or vice versa"""
        self.to_move = 1 - self.to_move

    def move_validity(self, start_pos: list, end_pos: list):
        # Checks if there is a piece, and if there is a piece, then if that piece is the same color as the player to move.
        piece_exists = self.board[start_pos[0]][start_pos[1]]
        piece_color = piece_exists % 2 if piece_exists else None
        correct_turn = piece_color == self.to_move if piece_exists else False
        target_has_own_piece = (
            self.board[end_pos[0]][end_pos[1]] % 2 == self.to_move
            if self.board[end_pos[0]][end_pos[1]]
            else False
        )

        if not piece_exists or not correct_turn or target_has_own_piece:
            return 0

        # Get the piece type and color
        piece = self.board[start_pos[0]][start_pos[1]]
        piece_type = piece
        is_white = piece % 2 == 1

        # Check if start and end positions are the same
        if start_pos == end_pos:
            return 0

        # Get piece-specific movement validation
        if piece_type in [1, 2]:  # Pawns
            if not self._is_valid_pawn_move(start_pos, end_pos, is_white):
                return 0
        elif piece_type in [3, 4]:  # Knights
            if not self._is_valid_knight_move(start_pos, end_pos):
                return 0
        elif piece_type in [5, 6]:  # Bishops
            if not self._is_valid_bishop_move(start_pos, end_pos):
                return 0
        elif piece_type in [7, 8]:  # Rooks
            if not self._is_valid_rook_move(start_pos, end_pos):
                return 0
        elif piece_type in [9, 10]:  # Queens
            if not self._is_valid_queen_move(start_pos, end_pos):
                return 0
        elif piece_type in [11, 12]:  # Kings
            if not self._is_valid_king_move(start_pos, end_pos):
                return 0

        # Check if move would put own king in check
        if self._would_move_put_king_in_check(start_pos, end_pos):
            return 0

        return 1
    
    """
        _move: For the current game.
    """
    def _is_valid_pawn_move(self, start_pos, end_pos, is_white):
        """Check if pawn move is valid"""
        start_row, start_col = start_pos
        end_row, end_col = end_pos
        direction = (
            -1 if is_white else 1
        )  # White moves up (decreasing row), black moves down (increasing row)

        # Check if moving in correct direction
        if (is_white and end_row >= start_row) or (
            not is_white and end_row <= start_row
        ):
            return 0

        # Forward move (no capture)
        if start_col == end_col:
            # Single square move
            if abs(end_row - start_row) == 1:
                return self.board[end_row][end_col] == 0
            # Double square move from starting position
            elif abs(end_row - start_row) == 2:
                if (is_white and start_row == 6) or (not is_white and start_row == 1):
                    middle_row = start_row + direction
                    return (
                        self.board[middle_row][end_col] == 0
                        and self.board[end_row][end_col] == 0
                    )
            return 0

        # Diagonal capture
        elif abs(end_col - start_col) == 1 and abs(end_row - start_row) == 1:
            return self.board[end_row][end_col] != 0

        return 0

    def _is_valid_knight_move(self, start_pos, end_pos):
        """Check if knight move is valid"""
        start_row, start_col = start_pos
        end_row, end_col = end_pos

        row_diff = abs(end_row - start_row)
        col_diff = abs(end_col - start_col)

        return (row_diff == 2 and col_diff == 1) or (row_diff == 1 and col_diff == 2)

    def _is_valid_bishop_move(self, start_pos, end_pos):
        """Check if bishop move is valid"""
        start_row, start_col = start_pos
        end_row, end_col = end_pos

        # Bishop moves diagonally
        if abs(end_row - start_row) != abs(end_col - start_col):
            return 0

        # Check if path is clear
        row_step = 1 if end_row > start_row else -1
        col_step = 1 if end_col > start_col else -1

        current_row = start_row + row_step
        current_col = start_col + col_step

        # Check all squares between start and end (excluding start and end)
        while current_row != end_row:
            if self.board[current_row][current_col] != 0:
                return 0
            current_row += row_step
            current_col += col_step

        return 1

    def _is_valid_rook_move(self, start_pos, end_pos):
        """Check if rook move is valid"""
        start_row, start_col = start_pos
        end_row, end_col = end_pos

        # Rook moves horizontally or vertically
        if start_row != end_row and start_col != end_col:
            return 0

        # Check if path is clear
        if start_row == end_row:  # Horizontal move
            start_col, end_col = min(start_col, end_col), max(start_col, end_col)
            for col in range(start_col + 1, end_col):
                if self.board[start_row][col] != 0:
                    return 0
        else:  # Vertical move
            start_row, end_row = min(start_row, end_row), max(start_row, end_row)
            for row in range(start_row + 1, end_row):
                if self.board[row][start_col] != 0:
                    return 0

        return 1

    def _is_valid_queen_move(self, start_pos, end_pos):
        """Check if queen move is valid (combines bishop and rook moves)"""
        start_row, start_col = start_pos
        end_row, end_col = end_pos

        # Queen moves like a bishop or rook
        if start_row == end_row or start_col == end_col:  # Rook-like move
            return self._is_valid_rook_move(start_pos, end_pos)
        elif abs(end_row - start_row) == abs(end_col - start_col):  # Bishop-like move
            return self._is_valid_bishop_move(start_pos, end_pos)

        return 0

    def _is_valid_king_move(self, start_pos, end_pos):
        """Check if king move is valid"""
        start_row, start_col = start_pos
        end_row, end_col = end_pos

        # King moves one square in any direction
        row_diff = abs(end_row - start_row)
        col_diff = abs(end_col - start_col)

        return row_diff <= 1 and col_diff <= 1

    """
        _move_on_board: Test with any board state.
    """
    def _is_valid_pawn_move_on_board(self, start_pos, end_pos, is_white, board):
        """Check if pawn move is valid on a specific board"""
        start_row, start_col = start_pos
        end_row, end_col = end_pos
        direction = -1 if is_white else 1

        # Check if moving in correct direction
        if (is_white and end_row >= start_row) or (
            not is_white and end_row <= start_row
        ):
            return 0

        # Forward move (no capture)
        if start_col == end_col:
            # Single square move
            if abs(end_row - start_row) == 1:
                return board[end_row][end_col] == 0
            # Double square move from starting position
            elif abs(end_row - start_row) == 2:
                if (is_white and start_row == 6) or (not is_white and start_row == 1):
                    middle_row = start_row + direction
                    return (
                        board[middle_row][end_col] == 0 and board[end_row][end_col] == 0
                    )
            return 0

        # Diagonal capture
        elif abs(end_col - start_col) == 1 and abs(end_row - start_row) == 1:
            return board[end_row][end_col] != 0

        return 0

    def _is_valid_knight_move_on_board(self, start_pos, end_pos, board):
        """Check if knight move is valid on a specific board"""
        start_row, start_col = start_pos
        end_row, end_col = end_pos

        row_diff = abs(end_row - start_row)
        col_diff = abs(end_col - start_col)

        return (row_diff == 2 and col_diff == 1) or (row_diff == 1 and col_diff == 2)

    def _is_valid_bishop_move_on_board(self, start_pos, end_pos, board):
        """Check if bishop move is valid on a specific board"""
        start_row, start_col = start_pos
        end_row, end_col = end_pos

        # Bishop moves diagonally
        if abs(end_row - start_row) != abs(end_col - start_col):
            return 0

        # Check if path is clear
        row_step = 1 if end_row > start_row else -1
        col_step = 1 if end_col > start_col else -1

        current_row = start_row + row_step
        current_col = start_col + col_step

        # Check all squares between start and end (excluding start and end)
        while current_row != end_row:
            if board[current_row][current_col] != 0:
                return 0
            current_row += row_step
            current_col += col_step

        return 1

    def _is_valid_rook_move_on_board(self, start_pos, end_pos, board):
        """Check if rook move is valid on a specific board"""
        start_row, start_col = start_pos
        end_row, end_col = end_pos

        # Rook moves horizontally or vertically
        if start_row != end_row and start_col != end_col:
            return 0

        # Check if path is clear
        if start_row == end_row:  # Horizontal move
            start_col, end_col = min(start_col, end_col), max(start_col, end_col)
            for col in range(start_col + 1, end_col):
                if board[start_row][col] != 0:
                    return 0
        else:  # Vertical move
            start_row, end_row = min(start_row, end_row), max(start_row, end_row)
            for row in range(start_row + 1, end_row):
                if board[row][start_col] != 0:
                    return 0

        return 1

    def _is_valid_queen_move_on_board(self, start_pos, end_pos, board):
        """Check if queen move is valid on a specific board"""
        start_row, start_col = start_pos
        end_row, end_col = end_pos

        # Queen moves like a bishop or rook
        if start_row == end_row or start_col == end_col:  # Rook-like move
            return self._is_valid_rook_move_on_board(start_pos, end_pos, board)
        elif abs(end_row - start_row) == abs(end_col - start_col):  # Bishop-like move
            return self._is_valid_bishop_move_on_board(start_pos, end_pos, board)

        return 0

    def _is_valid_king_move_on_board(self, start_pos, end_pos, board):
        """Check if king move is valid on a specific board"""
        start_row, start_col = start_pos
        end_row, end_col = end_pos

        # King moves one square in any direction
        row_diff = abs(end_row - start_row)
        col_diff = abs(end_col - start_col)

        return row_diff <= 1 and col_diff <= 1

    def _would_move_put_king_in_check(self, start_pos, end_pos):
        """Check if a move would put the moving player's king in check"""
        # Make a temporary move to test
        temp_board = [row[:] for row in self.board]
        temp_board[end_pos[0]][end_pos[1]] = temp_board[start_pos[0]][start_pos[1]]
        temp_board[start_pos[0]][start_pos[1]] = 0

        # Find the king's position after the move
        king_value = 11 if self.to_move == 1 else 12
        king_pos = None
        for row in range(8):
            for col in range(8):
                if temp_board[row][col] == king_value:
                    king_pos = [row, col]
                    break
            if king_pos:
                break

        if not king_pos:
            return 0  # King not found, shouldn't happen

        # Check if any opponent piece can attack the king
        opponent_color = 1 - self.to_move
        for row in range(8):
            for col in range(8):
                piece = temp_board[row][col]
                if piece and piece % 2 == opponent_color:
                    # Check if this piece can attack the king
                    if self._can_piece_attack_position(
                        [row, col], king_pos, temp_board
                    ):
                        return 1

        return 0

    def _can_piece_attack_position(self, piece_pos, target_pos, board):
        """Check if a piece at piece_pos can attack target_pos on the given board"""
        piece = board[piece_pos[0]][piece_pos[1]]
        piece_type = piece
        is_white = piece % 2 == 1

        # Use the same validation logic but with the temporary board
        if piece_type in [1, 2]:  # Pawns
            return self._is_valid_pawn_move_on_board(
                piece_pos, target_pos, is_white, board
            )
        elif piece_type in [3, 4]:  # Knights
            return self._is_valid_knight_move_on_board(piece_pos, target_pos, board)
        elif piece_type in [5, 6]:  # Bishops
            return self._is_valid_bishop_move_on_board(piece_pos, target_pos, board)
        elif piece_type in [7, 8]:  # Rooks
            return self._is_valid_rook_move_on_board(piece_pos, target_pos, board)
        elif piece_type in [9, 10]:  # Queens
            return self._is_valid_queen_move_on_board(piece_pos, target_pos, board)
        elif piece_type in [11, 12]:  # Kings
            return self._is_valid_king_move_on_board(piece_pos, target_pos, board)

        return 0

    def is_king_in_check(self, color):
        """Check if the king of the specified color is in check"""
        king_value = 11 if color == 1 else 12
        king_pos = None

        # Find the king
        for row in range(8):
            for col in range(8):
                if self.board[row][col] == king_value:
                    king_pos = [row, col]
                    break
            if king_pos:
                break

        if not king_pos:
            return False

        # Check if any opponent piece can attack the king
        opponent_color = 1 - color
        for row in range(8):
            for col in range(8):
                piece = self.board[row][col]
                if piece and piece % 2 == opponent_color:
                    if self._can_piece_attack_position(
                        [row, col], king_pos, self.board
                    ):
                        return True

        return False

    def is_checkmate(self, color):
        """Check if the specified color is in checkmate"""
        if not self.is_king_in_check(color):
            return False

        # Check if any legal move can get out of check
        for row in range(8):
            for col in range(8):
                piece = self.board[row][col]
                if piece and piece % 2 == color:
                    # Try all possible moves for this piece
                    for target_row in range(8):
                        for target_col in range(8):
                            if self.move_validity([row, col], [target_row, target_col]):
                                return False

        return True

    def is_stalemate(self, color):
        """Check if the specified color is in stalemate"""
        if self.is_king_in_check(color):
            return False

        # Check if any legal move exists
        for row in range(8):
            for col in range(8):
                piece = self.board[row][col]
                if piece and piece % 2 == color:
                    # Try all possible moves for this piece
                    for target_row in range(8):
                        for target_col in range(8):
                            if self.move_validity([row, col], [target_row, target_col]):
                                return False

        return True

    def get_legal_moves(self, position):
        """Get all legal moves for a piece at the given position"""
        legal_moves = []
        row, col = position

        # Check if there's a piece at the position
        if not self.board[row][col]:
            return legal_moves

        # Check if it's the piece's turn to move
        if self.board[row][col] % 2 != self.to_move:
            return legal_moves

        # Try all possible target positions
        for target_row in range(8):
            for target_col in range(8):
                if self.move_validity([row, col], [target_row, target_col]):
                    legal_moves.append([target_row, target_col])

        return legal_moves

    def get_all_legal_moves(self, color):
        """Get all legal moves for all pieces of the specified color"""
        all_moves = []

        for row in range(8):
            for col in range(8):
                piece = self.board[row][col]
                if piece and piece % 2 == color:
                    legal_moves = self.get_legal_moves([row, col])
                    for move in legal_moves:
                        all_moves.append(([row, col], move))

        return all_moves

    def is_game_over(self):
        """Check if the game is over (checkmate or stalemate)"""
        current_color = self.to_move

        if self.is_checkmate(current_color):
            return "checkmate"
        elif self.is_stalemate(current_color):
            return "stalemate"

        return False

    def reset(self):
        """Reset the board to initial position"""
        self.setup()
        self.to_move = 0  # Black starts

    def get_game_state(self):
        """Get the current state of the game"""
        state = {
            "board": [row[:] for row in self.board],
            "to_move": self.to_move,
            "is_check": self.is_king_in_check(self.to_move),
            "is_checkmate": self.is_checkmate(self.to_move),
            "is_stalemate": self.is_stalemate(self.to_move),
            "game_over": self.is_game_over(),
        }
        return state

    def display(self):
        # Some display code for nicer visuals.
        pass
