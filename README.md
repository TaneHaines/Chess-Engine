# Chess Board Implementation

A complete chess game implementation in Python with move validation, check detection, and game state management.

## Piece Representation

The board uses numeric values to represent pieces:

### White Pieces - Odd Numbers

- **Pawn**: 1
- **Knight**: 3
- **Bishop**: 5
- **Rook**: 7
- **Queen**: 9
- **King**: 11

### Black Pieces Even Numbers

- **Pawn**: 2
- **Knight**: 4
- **Bishop**: 6
- **Rook**: 8
- **Queen**: 10
- **King**: 12

### Empty Squares

- **Empty**: 0

## Board Coordinates

- **Rows**: 0-7 (0 = top rank, 7 = bottom rank)
- **Columns**: 0-7 (0 = leftmost file, 7 = rightmost file)
- **Turn System**: 0 = Black, 1 = White

## Core Methods

### Game Setup and Management

- `setup()`: Initialize the board with pieces in starting positions
- `reset()`: Reset the board to initial position
- `switch_turn()`: Switch between white and black turns

### Move Execution

- `move(notation)`: Execute a move using algebraic notation (e.g., "e2e4")
  - Returns: 100 for success, 0 for invalid move, or the value of captured piece
- `move_validity(start_pos, end_pos)`: Check if a move is legal

### Game State Analysis

- `is_king_in_check(color)`: Check if a king is in check
- `is_checkmate(color)`: Check if a player is in checkmate
- `is_stalemate(color)`: Check if a player is in stalemate
- `is_game_over()`: Check if the game has ended
- `get_game_state()`: Get comprehensive game state information

### Legal Move Generation

- `get_legal_moves(position)`: Get all legal moves for a piece at a position
- `get_all_legal_moves(color)`: Get all legal moves for all pieces of a color

## Move Validation Methods

### Current Board Validation

These methods validate moves on the current board state:

- `_is_valid_pawn_move(start_pos, end_pos, is_white)`
- `_is_valid_knight_move(start_pos, end_pos)`
- `_is_valid_bishop_move(start_pos, end_pos)`
- `_is_valid_rook_move(start_pos, end_pos)`
- `_is_valid_queen_move(start_pos, end_pos)`
- `_is_valid_king_move(start_pos, end_pos)`

### Hypothetical Board Validation

These methods validate moves on any specified board (useful for check detection):

- `_is_valid_pawn_move_on_board(start_pos, end_pos, is_white, board)`
- `_is_valid_knight_move_on_board(start_pos, end_pos, board)`
- `_is_valid_bishop_move_on_board(start_pos, end_pos, board)`
- `_is_valid_rook_move_on_board(start_pos, end_pos, board)`
- `_is_valid_queen_move_on_board(start_pos, end_pos, board)`
- `_is_valid_king_move_on_board(start_pos, end_pos, board)`

## Usage Examples

### Basic Game Setup

```python
from board import Board

# Create a new board
board = Board()

# Setup the initial position
board.setup()

# Make a move (e2 to e4)
result = board.move("e2e4")
if result == 100:
    print("Move successful!")
elif result == 0:
    print("Invalid move!")
else:
    print(f"Captured piece: {result}")
```

### Check Game State

```python
# Check if white is in check
if board.is_king_in_check(1):
    print("White is in check!")

# Check if game is over
game_status = board.is_game_over()
if game_status == "checkmate":
    print("Checkmate!")
elif game_status == "stalemate":
    print("Stalemate!")
```

### Get Legal Moves

```python
# Get legal moves for a piece at position [6, 4] (e2)
legal_moves = board.get_legal_moves([6, 4])
print(f"Legal moves for piece at e2: {legal_moves}")

# Get all legal moves for white
white_moves = board.get_all_legal_moves(1)
print(f"All legal moves for white: {white_moves}")
```

## Dependencies

- `numpy`: For board representation and array operations
- `matplotlib.pyplot`: For potential board visualization (currently placeholder)

## Installation

1. Ensure you have Python 3.6+ installed
2. Install required dependencies:
   ```bash
   pip install numpy matplotlib
   ```
3. Import the Board class in your Python code

## Architecture Notes

### Dual Validation System

The implementation uses two sets of validation methods:

- **Current board methods**: Validate moves on the actual game board
- **Hypothetical board methods**: Validate moves on temporary boards for check detection

This design allows the system to:

- Check if a move would put the king in check without modifying the actual board
- Support move generation and analysis without affecting game state
- Maintain clean separation between game logic and validation logic

### Move Notation

Moves are specified using algebraic notation in the format `startposEndpos`:

- `e2e4`: Move from e2 to e4
- `g1f3`: Move from g1 to f3
- `e7e5`: Move from e7 to e5

## Future Enhancements

- [ ] Castling implementation
- [ ] En passant capture
- [ ] Pawn promotion
- [ ] Move history tracking
- [ ] Board visualization with matplotlib

## Contributing

Feel free to contribute improvements, bug fixes, or new features to this chess implementation!

## License

This project is open source and available under the MIT License.

**Commercial Use**: This software is explicitly licensed for commercial use. See [COMMERCIAL_USE.md](COMMERCIAL_USE.md) for detailed information about commercial usage rights.
