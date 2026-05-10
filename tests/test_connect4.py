"""
Connect-4 Game - Test Suite
Unit tests for Connect-4 game logic.
@Author: Halim Dakir
"""

import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

from connect4 import Connect4


class TestBoardCreation:
    """Test board initialization."""

    def test_create_empty_board(self):
        game = Connect4()
        assert game.get_board() is not None
        assert len(game.get_board()) == 6  # 6 rows
        assert len(game.get_board()[0]) == 7  # 7 columns

    def test_board_starts_empty(self):
        game = Connect4()
        for row in game.get_board():
            for cell in row:
                assert cell == ' '


class TestDropToken:
    """Test token dropping mechanics."""

    def test_drop_token_falls_to_bottom(self):
        game = Connect4()
        game.drop_token(0, 'R')
        assert game.get_board()[5][0] == 'R'

    def test_tokens_stack_on_each_other(self):
        game = Connect4()
        game.drop_token(0, 'R')
        game.drop_token(0, 'Y')
        assert game.get_board()[5][0] == 'R'
        assert game.get_board()[4][0] == 'Y'


class TestPlayerTurns:
    """Test player turn mechanics."""

    def test_red_starts_first(self):
        game = Connect4()
        assert game.get_current_player() == 'R'

    def test_players_alternate_turns(self):
        game = Connect4()
        assert game.get_current_player() == 'R'
        game.drop_token(0, 'R')
        game.switch_player()
        assert game.get_current_player() == 'Y'
        game.drop_token(1, 'Y')
        game.switch_player()
        assert game.get_current_player() == 'R'


class TestInvalidMoves:
    """Test invalid move handling."""

    def test_cannot_drop_in_full_column(self):
        game = Connect4()
        for i in range(6):
            game.drop_token(0, 'R')
        result = game.drop_token(0, 'Y')
        assert result == -1

    def test_invalid_column_too_high(self):
        game = Connect4()
        result = game.drop_token(7, 'R')
        assert result == -1

    def test_invalid_column_negative(self):
        game = Connect4()
        result = game.drop_token(-1, 'R')
        assert result == -1


class TestWinConditions:
    """Test win detection."""

    def test_horizontal_win(self):
        game = Connect4()
        game.drop_token(0, 'R')
        game.drop_token(1, 'R')
        game.drop_token(2, 'R')
        game.drop_token(3, 'R')
        assert game.check_winner() == 'R'

    def test_vertical_win(self):
        game = Connect4()
        game.drop_token(0, 'Y')
        game.drop_token(0, 'Y')
        game.drop_token(0, 'Y')
        game.drop_token(0, 'Y')
        assert game.check_winner() == 'Y'

    def test_diagonal_win_ascending(self):
        game = Connect4()
        game.drop_token(0, 'R')
        game.drop_token(1, 'Y')
        game.drop_token(1, 'R')
        game.drop_token(2, 'Y')
        game.drop_token(2, 'Y')
        game.drop_token(2, 'R')
        game.drop_token(3, 'Y')
        game.drop_token(3, 'Y')
        game.drop_token(3, 'Y')
        game.drop_token(3, 'R')
        assert game.check_winner() == 'R'

    def test_diagonal_win_descending(self):
        game = Connect4()
        game.drop_token(3, 'Y')
        game.drop_token(2, 'R')
        game.drop_token(2, 'Y')
        game.drop_token(1, 'R')
        game.drop_token(1, 'R')
        game.drop_token(1, 'Y')
        game.drop_token(0, 'R')
        game.drop_token(0, 'R')
        game.drop_token(0, 'R')
        game.drop_token(0, 'Y')
        assert game.check_winner() == 'Y'

    def test_no_winner_yet(self):
        game = Connect4()
        game.drop_token(0, 'R')
        game.drop_token(1, 'Y')
        assert game.check_winner() is None


class TestDrawCondition:
    """Test draw detection."""

    def test_not_draw_at_start(self):
        game = Connect4()
        assert game.is_draw() == False

    def test_not_draw_with_winner(self):
        game = Connect4()
        for i in range(4):
            game.drop_token(i, 'R')
        assert game.is_draw() == False

    def test_draw_when_board_full(self):
        game = Connect4()
        for col in [0, 1, 4, 5]:
            for row in range(6):
                player = 'R' if row % 2 == 0 else 'Y'
                game.drop_token(col, player)
        for col in [2, 3, 6]:
            for row in range(6):
                player = 'Y' if row % 2 == 0 else 'R'
                game.drop_token(col, player)
        assert game.check_winner() is None
        assert game.is_draw() == True
        assert game.get_game_state() == 'DRAW'


class TestGameState:
    """Test game state reporting."""

    def test_get_game_state_in_progress(self):
        game = Connect4()
        game.drop_token(0, 'R')
        assert game.get_game_state() == 'IN_PROGRESS'

    def test_get_game_state_red_wins(self):
        game = Connect4()
        for i in range(4):
            game.drop_token(i, 'R')
        assert game.get_game_state() == 'RED_WINS'

    def test_get_game_state_yellow_wins(self):
        game = Connect4()
        for i in range(4):
            game.drop_token(i, 'Y')
        assert game.get_game_state() == 'YELLOW_WINS'
