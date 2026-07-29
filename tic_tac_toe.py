import random

board = [" ", " ", " ",
         " ", " ", " ",
         " ", " ", " "]


def print_board():
    print()
    print(board[0], "|", board[1], "|", board[2])
    print("--+---+--")
    print(board[3], "|", board[4], "|", board[5])
    print("--+---+--")
    print(board[6], "|", board[7], "|", board[8])
    print()


def check_winner(player):
    win_positions = [
        [0, 1, 2],
        [3, 4, 5],
        [6, 7, 8],
        [0, 3, 6],
        [1, 4, 7],
        [2, 5, 8],
        [0, 4, 8],
        [2, 4, 6]
    ]

    for position in win_positions:
        if (board[position[0]] == player and
                board[position[1]] == player and
                board[position[2]] == player):
            return True

    return False


def get_empty_positions():
    empty_positions = []

    for i in range(9):
        if board[i] == " ":
            empty_positions.append(i)

    return empty_positions


def minimax(is_maximizing):

    if check_winner("O"):
        return 10

    if check_winner("X"):
        return -10

    if " " not in board:
        return 0

    if is_maximizing:

        best_score = -1000

        for move in get_empty_positions():

            board[move] = "O"

            score = minimax(False)

            board[move] = " "

            best_score = max(best_score, score)

        return best_score

    else:

        best_score = 1000

        for move in get_empty_positions():

            board[move] = "X"

            score = minimax(True)

            board[move] = " "

            best_score = min(best_score, score)

        return best_score


def ai_move():

    best_score = -1000
    best_move = -1

    for move in get_empty_positions():

        board[move] = "O"

        score = minimax(False)

        board[move] = " "

        if score > best_score:
            best_score = score
            best_move = move

    board[best_move] = "O"


print("====================================")
print("      Tic-Tac-Toe AI (Minimax)")
print("====================================")
print("You = X")
print("Computer = O")

while True:

    print_board()

    try:
        position = int(input("Enter position (1-9): "))
    except ValueError:
        print("Please enter a valid number.")
        continue

    if position < 1 or position > 9:
        print("Invalid position! Please enter a number between 1 and 9.")
        continue

    if board[position - 1] != " ":
        print("This position is already occupied. Try again.")
        continue

    board[position - 1] = "X"

    if check_winner("X"):
        print_board()
        print("🎉 Congratulations! You Win!")
        break

    if " " not in board:
        print_board()
        print("🤝 It's a Draw!")
        break

    ai_move()

    print("\nComputer's Move:")
    print_board()

    if check_winner("O"):
        print("💻 Computer Wins!")
        break

    if " " not in board:
        print("🤝 It's a Draw!")
        break