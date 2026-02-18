import math
import copy

EMPTY = '.'
PLAYER = 'P'
AI = 'A'
BOARD_SIZE = 8

def create_board():
    board = [[EMPTY for _ in range(BOARD_SIZE)] for _ in range(BOARD_SIZE)]


    for r in range(3):
        for c in range(BOARD_SIZE):
            if (r + c) % 2 == 1:
                board[r][c] = AI

    for r in range(5, 8):
        for c in range(BOARD_SIZE):
            if (r + c) % 2 == 1:
                board[r][c] = PLAYER

    return board

def print_board(board):
    print("  " + " ".join(map(str, range(BOARD_SIZE))))
    for i in range(BOARD_SIZE):
        print(i, " ".join(board[i]))
    print()
def get_all_moves(board, piece):
    moves = []
    for r in range(BOARD_SIZE):
        for c in range(BOARD_SIZE):
            if board[r][c] == piece:
                moves.extend(get_valid_moves(board, r, c, piece))
    return moves

def get_valid_moves(board, r, c, piece):
    moves = []
    directions = [(-1, -1), (-1, 1)] if piece == PLAYER else [(1, -1), (1, 1)]

    for dr, dc in directions:
        nr, nc = r + dr, c + dc

        if 0 <= nr < BOARD_SIZE and 0 <= nc < BOARD_SIZE and board[nr][nc] == EMPTY:
            moves.append(((r, c), (nr, nc)))

        er, ec = nr, nc
        jr, jc = r + 2 * dr, c + 2 * dc
        if (
            0 <= jr < BOARD_SIZE and 0 <= jc < BOARD_SIZE and
            board[er][ec] not in (EMPTY, piece) and board[jr][jc] == EMPTY
        ):
            moves.append(((r, c), (jr, jc)))

    return moves
def make_move(board, move):
    new_board = copy.deepcopy(board)
    (r1, c1), (r2, c2) = move
    piece = new_board[r1][c1]

    new_board[r1][c1] = EMPTY
    new_board[r2][c2] = piece

    if abs(r2 - r1) == 2:
        new_board[(r1 + r2)//2][(c1 + c2)//2] = EMPTY

    return new_board

def evaluate(board):
    return sum(row.count(AI) for row in board) - sum(row.count(PLAYER) for row in board)

def minimax(board, depth, alpha, beta, maximizing):
    if depth == 0 or is_game_over(board):
        return evaluate(board), board

    if maximizing:
        max_eval = -math.inf
        best_move = None
        for move in get_all_moves(board, AI):
            eval_val, _ = minimax(make_move(board, move), depth - 1, alpha, beta, False)
            if eval_val > max_eval:
                max_eval = eval_val
                best_move = move
            alpha = max(alpha, eval_val)
            if beta <= alpha:
                break
        return max_eval, make_move(board, best_move) if best_move else board

    else:
        min_eval = math.inf
        best_move = None
        for move in get_all_moves(board, PLAYER):
            eval_val, _ = minimax(make_move(board, move), depth - 1, alpha, beta, True)
            if eval_val < min_eval:
                min_eval = eval_val
                best_move = move
            beta = min(beta, eval_val)
            if beta <= alpha:
                break
        return min_eval, make_move(board, best_move) if best_move else board

# ---------------- GAME OVER ----------------
def is_game_over(board):
    return not get_all_moves(board, PLAYER) or not get_all_moves(board, AI)

def get_winner(board):
    p = sum(row.count(PLAYER) for row in board)
    a = sum(row.count(AI) for row in board)
    return "Human Wins!" if p > a else "AI Wins!" if a > p else "Draw!"

# ---------------- PLAY GAME ----------------
def play_game():
    board = create_board()
    print("Welcome to Checkers AI!")
    mode = input("Choose mode: 1) Human vs AI  2) AI vs AI : ")

    print_board(board)
    turn = 'PLAYER'

    while not is_game_over(board):
        if turn == 'PLAYER':
            if mode == '1':
                moves = get_all_moves(board, PLAYER)
                print("Your moves:")
                for i, m in enumerate(moves):
                    print(i, m)
                choice = int(input("Choose move: "))
                board = make_move(board, moves[choice])
            else:
                _, board = minimax(board, 3, -math.inf, math.inf, False)
            turn = 'AI'

        else:
            print("AI thinking...")
            _, board = minimax(board, 3, -math.inf, math.inf, True)
            turn = 'PLAYER'

        print_board(board)

    print("GAME OVER:", get_winner(board))


if __name__ == "__main__":
    play_game()
