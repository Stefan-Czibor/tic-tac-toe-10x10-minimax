# It generates the new possible moves around the moves that were made
# already and because from the middle there are the most possibilites
# to make a sequence we gonna sort the moves according to the middle point
def generate_candidate_move(board, radius):
    mid = board.size // 2
    # We want the first move to be in the middle cell
    if len(board.moves_stack) == 0:
        return [(mid, mid)]
    
    # We don't want to store the same move twice that's why we use a set
    candidates = set()
    # We loop through the moves that were already made
    for move in board.moves_stack:
        row = move[0]
        col = move[1]

        # We are gonna inspect the radius of the move
        for d_row in range(-radius, radius + 1):
            for d_col in range(-radius, radius + 1):
                # We generate the new coordinates
                # Until we get to 0, we actually substract from the row and col 
                new_row = row + d_row
                new_col = col + d_col
                # Check if the new coordinates can be valid
                if board.is_in_bounds(new_row, new_col):
                    if board.is_empty(new_row, new_col):
                        # We append them to the candidates
                        candidates.add((new_row, new_col))

    # Calculates the Manhattan distance from the middle cell
    def distance_to_center(move):
        row = move[0]
        col = move[1]

        distance_row = abs(row - mid)
        distance_col = abs(col - mid)

        return distance_row + distance_col
    
    # We sort the moves according to the distance from the middle point.
    # The alpha-beta pruning will be the most effective if we first 
    # deal with the best possible moves.
    sorted_moves = sorted(candidates, key=distance_to_center)

    return sorted_moves