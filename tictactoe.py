
# Tic-Tac-Toe with Simple AI
# CodeOrbit Tech - Artificial Intelligence Internship

import math

board = [" " for i in range(9)]

def display_board():
    print()
    print(" " + board[0] + " | " + board[1] + " | " + board[2])
    print("---+---+---")
    print(" " + board[3] + " | " + board[4] + " | " + board[5])
    print("---+---+---")
    print(" " + board[6] + " | " + board[7] + " | " + board[8])
    print()

# Check whether a player has won
def check_winner(player):
    winning_positions = [
        [0, 1, 2],
        [3, 4, 5],
        [6, 7, 8],
        [0, 3, 6],
        [1, 4, 7],
        [2, 5, 8],
        [0, 4, 8],
        [2, 4, 6]
    ]

    for position in winning_positions:
        if (board[position[0]] == player and
            board[position[1]] == player and
            board[position[2]] == player):
            return True

    return False

# Check whether the board is full
def is_draw():
    return " " not in board

# Minimax algorithm
def minimax(is_maximizing):
    if check_winner("O"):
        return 1

    if check_winner("X"):
        return -1

    if is_draw():
        return 0

    if is_maximizing:
        best_score = -math.inf

        for i in range(9):
            if board[i] == " ":
                board[i] = "O"
                score = minimax(False)
                board[i] = " "
                best_score = max(score, best_score)

        return best_score

    else:
        best_score = math.inf

        for i in range(9):
            if board[i] == " ":
                board[i] = "X"
                score = minimax(True)
                board[i] = " "
                best_score = min(score, best_score)

        return best_score

# Find the best move for the computer
def computer_move():
    best_score = -math.inf
    best_move = -1

    for i in range(9):
        if board[i] == " ":
            board[i] = "O"
            score = minimax(False)
            board[i] = " "

            if score > best_score:
                best_score = score
                best_move = i

    if best_move != -1:
        board[best_move] = "O"
        print("Computer chooses position:", best_move + 1)

# Main game
def play_game():
    global board

    board = [" " for i in range(9)]

    print("\n===== TIC-TAC-TOE WITH AI =====")
    print("You are X and Computer is O")
    print("Choose positions from 1 to 9.")

    while True:
        display_board()

        try:
            player_move = int(input("Enter your position (1-9): "))
        except ValueError:
            print("Please enter a valid number.")
            continue

        if player_move < 1 or player_move > 9:
            print("Invalid position! Choose between 1 and 9.")
            continue

        if board[player_move - 1] != " ":
            print("Position already occupied! Try again.")
            continue

        board[player_move - 1] = "X"

        display_board()

        if check_winner("X"):
            print("Congratulations! You win!")
            break

        if is_draw():
            print("Game is a draw!")
            break

        computer_move()

        if check_winner("O"):
            display_board()
            print("Computer wins! Better luck next time.")
            break

        if is_draw():
            display_board()
            print("Game is a draw!")
            break

    display_board()


while True:
    play_game()

    choice = input("Do you want to play again? (yes/no): ").lower()

    if choice != "yes":
        print("Thank you for playing!")
        break
