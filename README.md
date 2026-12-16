# Tic-Tac-Toe 10x10 with Minimax AI

A console five-in-a-row game written in Python. Play against a computer opponent that uses minimax with alpha-beta pruning, or watch two AIs play each other.

Created as a credit project for the Programming 1 course at the Faculty of Mathematics and Physics, Charles University, Prague.

## Features

- Human vs. computer and computer vs. computer modes
- Configurable board size, winning length, search depth and search radius

## Getting started

You need Python 3.

```bash
git clone https://github.com/Stefan-Czibor/tic-tac-toe-10x10-minimax.git
cd tic-tac-toe-10x10-minimax
python main.py
```

## How to play

1. Choose a mode: `1` (human vs. computer) or `2` (computer vs. computer). Type `quit` to exit.
2. Set the options, or press Enter to keep the default.

| Setting | Default | Meaning |
|---|---|---|
| Board size | 10 | The board is size × size |
| Winning length | 5 | Number of symbols in a row needed to win |
| Search radius | 2 | How far from existing symbols the AI looks for moves |
| Search depth | 3 | How many moves ahead the AI looks |

In computer vs. computer mode, you can set the radius and depth of the second AI separately, so you can compare settings.

You play `X` and move first. The computer plays `O`. Enter a move as `row column`, counting from 0:

```
Your turn (X): 5 7
```

During your turn you can also type `help` or `quit`. Ctrl+C stops the game.

You win with an unbroken horizontal, vertical or diagonal line. The game is a draw if the board fills up first.

## How it works

### Project structure

| File | Responsibility |
|---|---|
| `main.py` | Menu, game loops and input validation |
| `Game_files/board.py` | Board state, placing and undoing moves, win detection |
| `Game_files/ai.py` | Minimax search with alpha-beta pruning |
| `Game_files/evaluator.py` | Heuristic scoring of a position |
| `Game_files/move_generator.py` | Candidate move generation and ordering |
| `Game_files/configurations.py` | Default game settings |
| `tests/test_board.py` | Unit tests |

### Search

The AI explores possible moves and replies up to the chosen depth. Alpha-beta pruning skips branches that cannot change the result. Instead of copying the board for each move, the search places a symbol and then undoes it using a move stack (`Board.step_back`). Wins are checked only around the last move.

### Candidate moves

Only empty cells within the search radius of an existing symbol are considered. They are sorted by Manhattan distance from the center, which helps pruning. On an empty board, the AI plays in the center.

### Evaluation

The evaluator checks every line segment (window) whose length equals the winning length. A window containing symbols of only one player scores 50ⁿ, where n is the number of symbols. Mixed windows score nothing. The result is the AI's total minus the opponent's total.

## Running the tests

```bash
pip install pytest
python -m pytest
```

## Limitations

- Higher search depth or radius, or a larger board, makes the AI much slower.
- The evaluation is tuned for the default winning length of 5.
- The interface is text only.
