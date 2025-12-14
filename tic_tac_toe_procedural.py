from typing import List


Board = List[str]


def create_board() -> Board:
    """Create empty tic-tac-toe board."""
    return [" "] * 9


def print_board(board: Board) -> None:
    """Print the current state of the board."""
    print()
    for row in range(3):
        start = row * 3
        row_cells = board[start : start + 3]
        print(" | ".join(cell if cell != " " else " " for cell in row_cells))
        if row < 2:
            print("-" * 9)
    print()


def check_winner(board: Board, player: str) -> bool:
    """Return True if the given player has a winning combination."""
    winning_combinations = [
        (0, 1, 2),  # rows
        (3, 4, 5),
        (6, 7, 8),
        (0, 3, 6),  # columns
        (1, 4, 7),
        (2, 5, 8),
        (0, 4, 8),  # diagonals
        (2, 4, 6),
    ]
    for a, b, c in winning_combinations:
        if board[a] == board[b] == board[c] == player:
            return True
    return False


def is_draw(board: Board) -> bool:
    """Return True if the board is full and there is no winner."""
    return all(cell != " " for cell in board)


def get_move(board: Board, player: str) -> int:
    """Ask the player for a valid move and return cell index."""
    while True:
        move_str = input(f"Player {player}, enter position (1-9): ").strip()
        try:
            position = int(move_str) - 1
            if position < 0 or position >= 9:
                print("Position must be in range 1-9.")
                continue
            if board[position] != " ":
                print("This position is already taken. Choose another one.")
                continue
            return position
        except ValueError:
            print("Invalid input. Enter an integer from 1 to 9.")


def main() -> None:
    """Run console tic-tac-toe game (procedural implementation)."""
    board = create_board()
    current_player = "X"

    while True:
        print_board(board)
        move = get_move(board, current_player)
        board[move] = current_player

        if check_winner(board, current_player):
            print_board(board)
            print(f"Player {current_player} wins!")
            break

        if is_draw(board):
            print_board(board)
            print("It's a draw!")
            break

        current_player = "O" if current_player == "X" else "X"


if __name__ == "__main__":
    main()