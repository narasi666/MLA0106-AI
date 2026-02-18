

N = 8  

def print_solution(board):
    """Display the chessboard with one valid queen placement."""
    for row in board:
        print(" ".join("Q" if x == 1 else "." for x in row))
    print("\n")


def is_safe(board, row, col):
    """Check if a queen can be safely placed at board[row][col]."""

    for i in range(row):
        if board[i][col] == 1:
            return False

    for i, j in zip(range(row - 1, -1, -1), range(col - 1, -1, -1)):
        if board[i][j] == 1:
            return False

    for i, j in zip(range(row - 1, -1, -1), range(col + 1, N)):
        if board[i][j] == 1:
            return False

    return True


def solve_nqueens(board, row):
    """Backtracking — stop after ONE solution."""
    if row >= N:  
        print_solution(board)
        return True  

    for col in range(N):
        if is_safe(board, row, col):
            board[row][col] = 1

            if solve_nqueens(board, row + 1):  # If solution found, stop
                return True

            board[row][col] = 0  # Backtrack

    return False


def solve():
    """Initialize board and start solver."""
    board = [[0] * N for _ in range(N)]
    if not solve_nqueens(board, 0):
        print("No solution exists.")


# Run the solver
solve()

