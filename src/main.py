"""
Tic-Tac-Toe Game Module
=======================

This module provides a simple command-line Tic-Tac-Toe game.
It demonstrates Pythonic class structures, constants, and basic I/O validation.
"""

import random
from typing import List, Tuple

# Module-level constants
PLAYERS: Tuple[str, str] = ('X', 'O')
WINNING_COMBINATIONS: Tuple[Tuple[int, int, int], ...] = (
    (0, 1, 2), (3, 4, 5), (6, 7, 8),  # Rows
    (0, 3, 6), (1, 4, 7), (2, 5, 8),  # Columns
    (0, 4, 8), (2, 4, 6)              # Diagonals
)


class TicTacToe:
    """
    A command-line Tic-Tac-Toe game implementation.
    """

    def __init__(self) -> None:
        """Initialize the game board and select a random starting player."""
        self.board: List[str] = [' '] * 9
        self.player_turn: str = random.choice(PLAYERS)
        print(f"Game initialized. The first player is {self.player_turn}.")

    def display_board(self) -> None:
        """Print the current state of the board to the console."""
        b = self.board
        print("\n")
        print(f" {b[0]} | {b[1]} | {b[2]} ")
        print("---+---+---")
        print(f" {b[3]} | {b[4]} | {b[5]} ")
        print("---+---+---")
        print(f" {b[6]} | {b[7]} | {b[8]} ")
        print("\n")

    def swap_player_turn(self) -> None:
        """Switch the turn to the other player."""
        self.player_turn = 'O' if self.player_turn == 'X' else 'X'

    def is_board_filled(self) -> bool:
        """
        Check if the board is completely filled.

        :return: ``True`` if no empty spaces remain, ``False`` otherwise.
        """
        return ' ' not in self.board

    def make_move(self, position: int) -> bool:
        """
        Attempt to place the current player's mark on the board.

        :param position: The 0-indexed position on the board (0-8).
        :return: ``True`` if the move was valid and successful, ``False`` otherwise.
        """
        if self.board[position] == ' ':
            self.board[position] = self.player_turn
            return True
        return False

    def has_player_won(self) -> bool:
        """
        Check if the current player has won the game.

        :return: ``True`` if the current player has a winning combination, ``False`` otherwise.
        """
        for combo in WINNING_COMBINATIONS:
            if all(self.board[i] == self.player_turn for i in combo):
                return True
        return False

    def start(self) -> None:
        """Start and manage the main game loop."""
        while True:
            self.display_board()
            print(f"{self.player_turn}'s turn. Enter your move (1-9): ")
            
            try:
                move_input = int(input().strip())
            except ValueError:
                print("Error: Please enter a valid number between 1 and 9.")
                continue

            if not (1 <= move_input <= 9):
                print("Error: Move must be between 1 and 9. Try again.")
                continue

            # Convert 1-based user input to 0-based internal index
            position = move_input - 1

            if self.make_move(position):
                if self.has_player_won():
                    self.display_board()
                    print(f"Game Over: {self.player_turn} wins!")
                    break
                
                if self.is_board_filled():
                    self.display_board()
                    print("Game Over: It's a tie!")
                    break
                
                self.swap_player_turn()
            else:
                print("Error: That spot is already taken. Try again.")


if __name__ == "__main__":
    game = TicTacToe()
    game.start()
