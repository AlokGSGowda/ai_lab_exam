# Tic-Tac-Toe using Minimax Algorithm

board = [" "] * 9

wins = [
    (0, 1, 2), (3, 4, 5), (6, 7, 8),
    (0, 3, 6), (1, 4, 7), (2, 5, 8),
    (0, 4, 8), (2, 4, 6)
]


# Display the board
def display():
    print()
    for i in range(0, 9, 3):
        print(" | ".join(board[i:i+3]))
        if i < 6:
            print("---------")
    print()


# Check winning condition
def win(player):
    for a, b, c in wins:
        if board[a] == board[b] == board[c] == player:
            return True
    return False


# Minimax algorithm
def minimax(isMax):

    if win("O"):
        return 1

    if win("X"):
        return -1

    if " " not in board:
        return 0

    if isMax:
        best = float("-inf")

        for i in range(9):
            if board[i] == " ":
                board[i] = "O"
                best = max(best, minimax(False))
                board[i] = " "

    else:
        best = float("inf")

        for i in range(9):
            if board[i] == " ":
                board[i] = "X"
                best = min(best, minimax(True))
                board[i] = " "

    return best


# Find best move for computer
def best_move():

    best = float("-inf")
    move = -1

    for i in range(9):
        if board[i] == " ":
            board[i] = "O"
            score = minimax(False)
            board[i] = " "

            if score > best:
                best = score
                move = i

    return move


# Main program
print("TIC-TAC-TOE")
print("You are X")
print("Computer is O")

print("\nBoard Positions:")
print("1 | 2 | 3")
print("---------")
print("4 | 5 | 6")
print("---------")
print("7 | 8 | 9")

player = "X"

while True:

    display()

    if player == "X":

        try:
            pos = int(input("Enter position (1-9): ")) - 1
        except ValueError:
            print("Invalid move. Try again.")
            continue

        if pos < 0 or pos > 8 or board[pos] != " ":
            print("Invalid move. Try again.")
            continue

    else:
        pos = best_move()
        print("Computer chose position:", pos + 1)

    board[pos] = player

    if win(player):
        display()

        if player == "X":
            print("You win!")
        else:
            print("Computer wins!")

        break

    if " " not in board:
        display()
        print("Draw!")
        break

    if player == "X":
        player = "O"
    else:
        player = "X"