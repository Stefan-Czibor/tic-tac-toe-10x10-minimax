import pytest
from Game_files.board import Board, EMPTY
from Game_files.ai import choose_move
from Game_files.evaluator import evaluate_board
from Game_files.move_generator import generate_candidate_move
from main import analize_move

# Board testing
def test_place_and_get():
    # We create a 5x5 board with a win sequence of 3
    board = Board(5, 3)
    # Place an X on (1, 1)
    board.place(1, 1, 'X')
    # We check if there is an X on (1, 1)
    assert board.get(1, 1) == 'X'

def test_invalid_move():
    board = Board(5, 3)
    # Place a piece on (1, 1)
    board.place(1, 1, "X")
    # Try to place another piece on the very same spot
    # pytest.raises checks if we recieve an error
    with pytest.raises(ValueError):
        board.place(1, 1, "O")

def test_step_back():
    board = Board(5, 3)
    # We place an X on the (2,2) field
    board.place(2, 2, 'X')
    # We delete the last move
    board.step_back()
    # We check if the cell is empty again
    assert board.get(2, 2) == EMPTY


def test_winner_diagonal():
    # This function checks if the diagonal win detection works
    board = Board(5, 3)
    board.place(0, 0, 'X')
    board.place(1, 1, 'X')
    board.place(2, 2, 'X')
    assert board.winner() == "X"


def test_board_full():
    # We make a tiny 2x2 board
    board = Board(2, 2)
    # Fill it up entirely
    board.place(0, 0, 'X')
    board.place(0, 1, 'X')
    board.place(1, 0, "X")
    board.place(1, 1, 'X')
    # Check if it is full
    assert board.is_full() is True


# Evaluator testing
def test_empty_board_score():
    # create a board
    board = Board(5, 3)
    # Check if anyone has an advantage on the freshly created board
    assert evaluate_board(board, 'X', 'O') == 0

def test_evaluator_making_right_evaluations():
    # make the first board
    board_1 = Board(5, 3)
    # make a sequence of 
    board_1.place(0, 0, "O")
    board_1.place(0, 1, "O")

    # evaluation of the first board
    score_1 = evaluate_board(board_1, me="O", opp="X")

    # second board
    board_2 = Board(5, 3)
    # sequence of one
    board_2.place(0, 0, "O")

    # evaluation of the second board
    score_2 = evaluate_board(board_2, me="O", opp="X")

    # The longer sequence must have a higher score
    assert score_1 > score_2

# Move generator testing
def test_first_move_center():
    # Create a 5x5 board
    board = Board(5, 3)
    # On an empty board the first move has to be the center
    moves = generate_candidate_move(board, radius=1)
    # Did we append to the moves array the center position?
    assert moves == [(2, 2)]


# AI testing
def test_ai_returns_move():
    board = Board(5, 3)
    # The AI should return a legal move on an empty board
    move = choose_move(board, depth=1, radius=1, me='O', opp='X')
    assert move is not None


def test_ai_can_win():
    # The AI should take the winning move if possible
    board = Board(5, 3)

    # O is now the AI
    # We set up a situation where the AI should win immadiately
    board.place(0, 0, "O")
    board.place(0, 1, "O")
    # AI chooses what move to make
    move = choose_move(board, depth=3, radius=2, me='O', opp='X')
    # The AI should choose (0, 2) as it would win with a horizontal sequence
    assert move == (0, 2)

def test_ai_block_human_win():
    board = Board(5, 3)
    # Human (X) moves
    board.place(0, 0, "X")
    board.place(1, 1, "X")
    # AI must choose for it's next move the (2, 2) field
    move = choose_move(board, depth=2, radius=2, me='O', opp='X')
    
    assert move == (2, 2)

# main testing
def test_invalid_input():
    # Check if it raises an error if we give a string instead of integers
    with pytest.raises(ValueError):
        analize_move("Bla bla bla", 3)
    
    # Check if it raises an error if we give only one number instead of two
    with pytest.raises(ValueError):
        analize_move("2", 5)