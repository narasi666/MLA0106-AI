import random

def print_board(board):
    for row in board:
        print(" | ".join(row))
        print("-" * 9)

def check_winner(board, player):

    for i in range(3):
        if all(board[i][j] == player for j in range(3)):  
            return True
        if all(board[j][i] == player for j in range(3)):  
            return True
    if all(board[i][i] == player for i in range(3)):  
        return True
    if all(board[i][2 - i] == player for i in range(3)):  
        return True
    return False

def board_full(board):
    return all(board[i][j] != ' ' for i in range(3) for j in range(3))

def human_move(board):
    while True:
        try:
            move = input("Enter your move as row and column (0 1 2): ")
            row, col = map(int, move.split())
            if row in range(3) and col in range(3) and board[row][col] == ' ':
                board[row][col] = 'X'
                break
            else:
                print("Invalid move! Try again.")
        except:
            print("Invalid input. Enter two numbers.")

def ai_move(board):
    available = [(i, j) for i in range(3) for j in range(3) if board[i][j] == ' ']
    if available:
        row, col = random.choice(available)
        board[row][col] = 'O'

def tic_tac_toe():
    board = [[' ' for _ in range(3)] for _ in range(3)]
    print_board(board)

    while True:
        human_move(board)
        print_board(board)
        if check_winner(board, 'X'):
            print("Human wins!")
            break
        if board_full(board):
            print("Draw!")
            break

        ai_move(board)
        print("AI's move:")
        print_board(board)
        if check_winner(board, 'O'):
            print("AI wins!")
            break
        if board_full(board):
            print("Draw!")
            break

if __name__ == "__main__":
    tic_tac_toe()
