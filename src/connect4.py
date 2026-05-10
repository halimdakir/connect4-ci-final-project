"""
Connect-4 Game Implementation
A simple Connect-4 game with full game logic for CI/CD demonstration.
@Author: Halim Dakir
"""


class Connect4:
    """Main game class for Connect-4."""

    def __init__(self):
        # Standard Connect-4 board is 7 columns x 6 rows
        self.rows = 6
        self.cols = 7
        self.board = [[' ' for _ in range(self.cols)] for _ in range(self.rows)]
        self.current_player = 'R'  # Red always starts

    def get_board(self):
        return self.board

    def drop_token(self, col, player):
        # Check if column is valid
        if col < 0 or col >= self.cols:
            return -1

        # Start from bottom row and find first empty spot
        for row in range(self.rows - 1, -1, -1):
            if self.board[row][col] == ' ':
                self.board[row][col] = player
                return row
        return -1  # Column full

    def get_current_player(self):
        return self.current_player

    def switch_player(self):
        # Toggle between R and Y
        self.current_player = 'Y' if self.current_player == 'R' else 'R'

    def check_winner(self):
        # Horizontal check
        for row in range(self.rows):
            for col in range(self.cols - 3):
                if (self.board[row][col] != ' ' and
                        self.board[row][col] == self.board[row][col + 1] ==
                        self.board[row][col + 2] == self.board[row][col + 3]):
                    return self.board[row][col]

        # Vertical check
        for row in range(self.rows - 3):
            for col in range(self.cols):
                if (self.board[row][col] != ' ' and
                        self.board[row][col] == self.board[row + 1][col] ==
                        self.board[row + 2][col] == self.board[row + 3][col]):
                    return self.board[row][col]

        # Diagonal / (going up)
        for row in range(3, self.rows):
            for col in range(self.cols - 3):
                if (self.board[row][col] != ' ' and
                        self.board[row][col] == self.board[row - 1][col + 1] ==
                        self.board[row - 2][col + 2] == self.board[row - 3][col + 3]):
                    return self.board[row][col]

        # Diagonal \ (going down)
        for row in range(self.rows - 3):
            for col in range(self.cols - 3):
                if (self.board[row][col] != ' ' and
                        self.board[row][col] == self.board[row + 1][col + 1] ==
                        self.board[row + 2][col + 2] == self.board[row + 3][col + 3]):
                    return self.board[row][col]

        return None

    def is_draw(self):
        # If someone won, it's not a draw
        if self.check_winner() is not None:
            return False
        # Check if top row has any empty space left
        for col in range(self.cols):
            if self.board[0][col] == ' ':
                return False
        return True

    def get_game_state(self):
        winner = self.check_winner()
        if winner == 'R':
            return 'RED_WINS'
        elif winner == 'Y':
            return 'YELLOW_WINS'
        elif self.is_draw():
            return 'DRAW'
        else:
            return 'IN_PROGRESS'
