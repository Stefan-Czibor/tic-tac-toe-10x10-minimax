EMPTY = '·'

class Board:
    def __init__(self, size, win_length):
        self.size = size
        self.win_length = win_length

        self.matrix = []
        # Let's fill up the board
        for _ in range(self.size):
            row = []

            for _ in range(self.size):
                row.append(EMPTY)
            
            self.matrix.append(row)
        
        # will be useful at the minimax algorithm
        # we will backtrack the move with this array
        self.moves_stack = []
        # Stores the last move so later on the winner
        # detection can be done from there instead
        # of chechking the whole game board
        self.last_move = None

    # check if we choosed an actual valid coordinate
    def is_in_bounds(self, row, col):
        return 0 <= row < self.size and 0 <= col < self.size
    
    # returns who is on the given coordinate
    def get(self, row, col):
        return self.matrix[row][col]
    
    def is_empty(self, row, col):
        if self.get(row, col) == EMPTY:
            return True
        return False
    
    # We place the given player onto the coordinate
    def place(self, row, col, player):
        # Check the invalid moves
        if self.is_in_bounds(row, col) is False:
            raise ValueError('Brother you think outside the box too much!')
        if self.is_empty(row, col) is False:
            raise ValueError("Brother look for someone else, she is taken!")
        
        # We mark the coordinate as taken
        self.matrix[row][col] = player
        self.moves_stack.append((row, col))
        self.last_move = (row, col)

    # an essential part of the minimax algorithm is
    # the step back where it checks the outcome
    # of a move and steps back so it can discover
    # the other moves also
    def step_back(self):
        # No moves were made yet
        if len(self.moves_stack) == 0:
            return
        
        row, col = self.moves_stack.pop()
        self.matrix[row][col] = EMPTY

        if len(self.moves_stack) == 0:
            self.last_move = None
        else:
            self.last_move = self.moves_stack[-1]

    # Check if the matrix is full
    def is_full(self):
        for row in range(self.size):
            for col in range(self.size):
                if self.matrix[row][col] == EMPTY:
                    return False
        
        return True
    
    # It counts how many same symbols are connected in a line
    def count_direction(self, row, col, d_row, d_col, player):
        count = 0

        new_row = row + d_row
        new_col = col + d_col

        while self.is_in_bounds(new_row, new_col) and self.get(new_row, new_col)==player:
            count += 1
            new_row += d_row
            new_col += d_col
        
        return count
    
    # With the help of the previous function it checks if someone
    # has actually won 
    def check_winner_from(self, row, col):
        player = self.get(row, col)

        if player == EMPTY:
            return None
        
        DIRECTIONS = (
            (1, 0),     # vertical
            (0, 1),     # horizontal
            (1, 1),     # diagonal down-right
            (1, -1)     # diagonal down-left
        )

        for direction in DIRECTIONS:
            d_row = direction[0]
            d_col = direction[1]

            total = 1
            # We add the count_direction value so if there is a sequence long enough we actually won
            total += self.count_direction(row, col, d_row, d_col, player)
            # Because in the DIRECTIONS we only specified half of the possible
            #  directions we want to check also the other way around
            total += self.count_direction(row, col, -d_row, -d_col, player)

            # the player has the a series long enough to win
            if total >= self.win_length:
                return player
        
        # The sequence is shorter than the win_length
        return None
    
    # Checks if anyone actually won the game
    def winner(self):
        # If there wasn't any moves yet no one could win
        if self.last_move is None:
            return None
        
        row = self.last_move[0]
        col = self.last_move[1]

        return self.check_winner_from(row, col)
    
    # Prints out the game board
    def make_the_board(self):
        text = "   "

        # Prints the column numbers
        for column in range(self.size):
            if column < 10:
                text += " " + str(column) + " "
            # two digit numbers need more space
            else:
                text += str(column) + " "
        
        text += "\n"

        # Prints the row numbers
        for row in range(self.size):
            if row < 10:
                text += " " + str(row) + " "
            else:
                text += str(row) + " "
            # And also what's inside the game field
            for col in range(self.size):
                text += " " + self.matrix[row][col] + " "
            
            text += "\n"
        
        return text