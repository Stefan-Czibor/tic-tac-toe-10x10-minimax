import math
from Game_files.evaluator import evaluate_board
from Game_files.move_generator import generate_candidate_move

def minimax_alpha_beta(board, depth, alpha, beta, maximazing, me, opp, radius):
    winner = board.winner()     # me/computer/none

    WIN_SCORE = board.win_length ** (board.win_length ** 2)
    if winner == me:            # If I won
        # The greater the depth the earlier we win
        return WIN_SCORE + depth, None    
    
    if winner == opp:           # If I lost
        return -WIN_SCORE - depth, None
    
    # Because of the recursion we will eventually
    # get to the 0-depth
    if depth == 0:
        # At that time we want to evaulate the whole
        # board to see how good that position is for us
        score = evaluate_board(board, me, opp)
        return score, None
    
    # It's a TIE so the value is 0
    if board.is_full():
        return 0, None
    
    # We only want the smart moves. For example we don't
    # even think about randomly choosing a corner cell
    moves = generate_candidate_move(board, radius)
    # If there is no smart move we evaluate the current board
    if len(moves) == 0:
        score = evaluate_board(board, me, opp)
        return score, None
    
    # we inicialize the best move
    best_move = None

    # MAX player is on turn
    if maximazing:
        # By default the so far found best value is actually the worst
        best_score = -math.inf

        # We check all the possible smart moves
        for row, col in moves:
            # We make our move
            board.place(row, col, me)
            # We call recursively the minimax algortithm, 
            # the next to make a move is going to be MIN
            score, _ = minimax_alpha_beta(board, depth-1, alpha, beta, False, me, opp, radius)
            # We do the backtracking
            board.step_back()

            # We want the best score to be the largest possible
            if score > best_score:
                best_score = score
                # If that's the best score than that must be the best move
                best_move = (row, col)

            # Alpha is always the best value for the MAX player
            if best_score > alpha:
                alpha = best_score
            
            # Alpha-beta pruning is happening here
            if alpha >= beta:
                break
        
        return best_score, best_move
    
    # MIN is on turn
    else:
        best_score = math.inf

        for row, col in moves:
            board.place(row, col, opp)
            score, _ = minimax_alpha_beta(board, depth-1, alpha, beta, True, me, opp, radius)
            board.step_back()

            if score < best_score:
                best_score = score
                best_move = (row, col)

            if best_score < beta:
                beta = best_score

            if alpha >= beta:
                break
        
        return best_score, best_move
    
def choose_move(board, depth, radius, me, opp):
    alpha = - math.inf
    beta = math.inf

    maximazing = True

    _, move  = minimax_alpha_beta(board, depth, alpha, beta, maximazing, me, opp, radius)

    # We found a valid move
    if move is not None:
        return move
    # If we don't have valid moves we will generate them
    moves = generate_candidate_move(board, radius)

    # If we could generate moves
    if len(moves) > 0:
        # We want the first one because that's the best one
        return moves[0]
    
    # If there is no other choice left (for example full board)
    return None