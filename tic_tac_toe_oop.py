from typing import List


class TicTacToe:
    """
    Опис класу:
        Реалізує консольну гру «Хрестики-нулики» з використанням
        об’єктно-зорієнтованого підходу.
    """

    def __init__(self) -> None:
        """Initialize empty board and starting player."""
        self.board: List[str] = [" "] * 9
        self.current_player: str = "X"

    def print_board(self) -> None:
        """Print the current state of the board."""
        print()
        for row in range(3):
            start = row * 3
            row_cells = self.board[start : start + 3]
            print(" | ".join(cell if cell != " " else " " for cell in row_cells))
            if row < 2:
                print("-" * 9)
        print()

    def check_winner(self, player: str) -> bool:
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
            if self.board[a] == self.board[b] == self.board[c] == player:
                return True
        return False

    def is_draw(self) -> bool:
        """Return True if the board is full and there is no winner."""
        return all(cell != " " for cell in self.board)

    def get_move(self) -> int:
        """Ask the current player for a valid move and return cell index."""
        while True:
            move_str = input(
                f"Player {self.current_player}, enter position (1-9): "
            ).strip()
            try:
                position = int(move_str) - 1
                if position < 0 or position >= 9:
                    print("Position must be in range 1-9.")
                    continue
                if self.board[position] != " ":
                    print("This position is already taken. Choose another one.")
                    continue
                return position
            except ValueError:
                print("Invalid input. Enter an integer from 1 to 9.")

    def switch_player(self) -> None:
        """Switch the current player from X to O or from O to X."""
        self.current_player = "O" if self.current_player == "X" else "X"

    def play(self) -> None:
        """Run the main game loop."""
        while True:
            self.print_board()
            move = self.get_move()
            self.board[move] = self.current_player

            if self.check_winner(self.current_player):
                self.print_board()
                print(f"Player {self.current_player} wins!")
                break

            if self.is_draw():
                self.print_board()
                print("It's a draw!")
                break

            self.switch_player()


def main() -> None:
    """Create and run a TicTacToe game instance."""
    game = TicTacToe()
    game.play()


if __name__ == "__main__":
    main()