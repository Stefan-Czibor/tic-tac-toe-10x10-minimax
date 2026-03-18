# The function checks a window and how much 
# score does that window has
# Basically the window is an array that has 
# win_length elements
def score_window(window, player, enemy, scores):
    count_player = 0

    for cell in window:
        if cell == player:
            count_player += 1
        # If it has an enemy it is
        # impossible for us to win
        elif cell == enemy:
            return 0
    
    # We want to return the score
    # that the window has
    if count_player in scores:
        return scores[count_player]
    
    # Just to be sure, but theoretically
    # never should happen
    return 0

# This function evaluates the whole board
def evaluate_board(board, me, opp):
    # How long of a consecutive series do we
    # need to win the game
    win_length = board.win_length

    # The scores for each length of a consecutive series
    scores = {}
    for i in range(board.win_length + 1):
        if i == 0:
            scores[i] = 0
        else:
            scores[i] = 50 ** i

    # the score sum for us and the opponent
    total_me = 0
    total_opp = 0

    DIRECTIONS = (
        (0, 1),     # right
        (1, 0),     # down
        (1, 1),     # diagonally down-right
        (1, -1)     # diagonally down-left
    )

    # We loop through the whole board
    for row in range(board.size):
        for col in range(board.size):
            # from each cell we check all 4 possible direction
            for dx, dy in DIRECTIONS:
                # we create a window for each cell
                window = []
                for i in range(win_length):
                    # calculate the new row and cell coordinates
                    # that we will want to put in to the window to evaluate
                    new_row = row + dx * i
                    new_col = col + dy * i
                    # If the new row and column is within the board
                    if 0 <= new_row < board.size and 0 <= new_col < board.size:
                        # We append player from that coordinate
                        window.append(board.get(new_row, new_col))
                # We will only want to evaluate if the length of the
                # window is the same as the win_length
                if len(window) == win_length:
                    # We increase the score sum for each player
                    total_me += score_window(window, me, opp, scores)
                    total_opp += score_window(window, opp, me, scores)
    # If > 0 we are winning, if < 0 the opponent is winning
    return total_me - total_opp