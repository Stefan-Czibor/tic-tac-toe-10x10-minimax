from Game_files.configurations import GameConfigurations
from Game_files.board import Board
from Game_files.ai import choose_move

HUMAN = 'X'
COMPUTER = 'O'

# Checks if the choosen move is valid
def analize_move(line, size):
    data = line.split()

    if len(data) != 2:
        raise ValueError("Man this game is exactly 2 dimensional.\nGive me 2 coordinates!")
    
    try:
        row = int(data[0])
        col = int(data[1])
    except ValueError:
        raise ValueError("I expect numbers!")

    if row < 0 or row >= size or col < 0 or col >= size:
        raise ValueError(f"Choose 2 numbers between 0 and {size - 1}")
    
    return (row, col)

def human_vs_computer(configuration):
    # Basic inicialization of the game
    board = Board(configuration.size, configuration.win_length)
    current_player = HUMAN
    print("Tic-tac-toe game")
    print("You are X and the computer is O")
    help()
    print()

    while True:
        # Prints out the board
        print(board.make_the_board())
        # checks for a winner
        winner = board.winner()

        # Someone won the game
        if winner is not None:
            print("END! The winner is:", winner)
            return
        
        # If the board is full no one can make a move
        # so it's a draw
        if board.is_full():
            print("END! DRAW")
            return
        
        if current_player == HUMAN:
            line = input("Your turn (X): ").strip()

            if line.lower() == "help":
                help()
                continue

            if line.lower() == "quit":
                print("QUIT")
                return
            try:
                move = analize_move(line, configuration.size)
                row, col = move
                # We actually make the move
                board.place(row, col, HUMAN)
                # We set the current player to be the computer
                current_player = COMPUTER
            except ValueError as e:
                print()
                print(f"Error: {e}")
                print("Try again!")
                print()
                continue
        
        # The current player is the computer
        else:
            print("Computer is thinking...")
            move = choose_move(board, configuration.max_depth, configuration.neighbour_radius, COMPUTER, HUMAN)

            # For example the board is full
            if move is None:
                print("There is no field to go to...")
                return
            
            # Otherwise the computer chooses a field
            row, col = move
            board.place(row, col, COMPUTER)

            print(f"The computer has choosen: {row} {col}")
            current_player = HUMAN


def computer_vs_computer(configuration, depth2, radius2):
    board = Board(configuration.size, configuration.win_length)

    AI_ISTVAN = "X"   # István and Máté are Hungarian names
    AI_MATE = "O"

    current_player = AI_ISTVAN

    print("Tic-tac-toe game")
    print("AI_ISTVÁN = X and AI_MÁTÉ = O")
    print()

    while True:
        # Prints the board
        print(board.make_the_board())

        winner = board.winner()
        if winner is not None:
            print("END! Winner: ", winner)
            return
        
        if board.is_full():
            print("END! Draw")
            return
        
        # Istvan is on turn
        if current_player == AI_ISTVAN:
            print("AI_ISTVÁN (X) is thinking...")
            move = choose_move(board, configuration.max_depth, configuration.neighbour_radius, AI_ISTVAN, AI_MATE)

            if move is None:
                print("AI_ISTVÁN cannot make a move.")
                return
            
            row = move[0]
            col = move[1]

            board.place(row, col, AI_ISTVAN)
            print(f"AI_ISTVÁN made a move: {row} {col}")
            current_player = AI_MATE

        # Mate is on turn
        else:
            print("AI_MÁTÉ (O) is thinking...")
            move = choose_move(board, depth2, radius2, AI_MATE, AI_ISTVAN)

            if move is None:
                print("AI_MÁTÉ cannot make a move.")
                return
            
            row = move[0]
            col = move[1]

            board.place(row, col, AI_MATE)
            print(f"AI_MÁTÉ made a move: {row} {col}")
            current_player = AI_ISTVAN


def help():
    print("Commands:")
    print("     row col  for example: 5 7")
    print("     help")
    print("     quit")

def read_configuration(prompt, default_value):
    try:
        line = input(prompt).strip()
        # We pressed enter so we wanted the default walue
        if line == "":
            return default_value
        
        value = int(line)
        return value
    
    except (ValueError, KeyboardInterrupt):
        print("Not a number, by default it is going to be: ", default_value)
        return default_value
    
def main():
        print()
        print("Start:")
        print(" 1) human vs machine")
        print(" 2) computer vs computer")
        print()

        mode = ""
        # We only accept 1 or 2
        while mode not in ('1', '2'):
            mode = input("Choose 1 or 2:    ").strip()
            if mode == "quit": 
                return
            
        configuration = GameConfigurations()

        print()
        print("Settings (Enter = Default values):")

        # We read the configurations one by one
        configuration.size = read_configuration("Board size (default: 10): ", 10)
        configuration.win_length = read_configuration("Winner series length (default: 5): ", 5)
        configuration.neighbour_radius = read_configuration("Radius of the AI searching moves (default: 2): ", 2)
        configuration.max_depth = read_configuration("The depth of the search for the AI (default: 3): ", 3)

        try:
            if mode == '1':
                print()
                human_vs_computer(configuration)
            else:
                radius2 = read_configuration("Other computer's radius for move seeking (default: 2): ", 2)
                depth2 = read_configuration("Other computer's search depth (default: 3): ", 3)
                print()
                computer_vs_computer(configuration, depth2, radius2)

        except KeyboardInterrupt:
            print()
            print("Game ended by user (Ctrl+C), bye!")
        except Exception as e:
            print()
            print(f"An unexpected error occurred: {e}")

if __name__ == "__main__":
    main()