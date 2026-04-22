import random

N = 8


# STATE + HEURISTIC 

def random_board():
    return [random.randint(0, N-1) for _ in range(N)]


def heuristic(board):
    # attacking queen pairs
    h = 0
    for i in range(N):
        for j in range(i+1, N):
            if board[i] == board[j] or abs(board[i]-board[j]) == abs(i-j):
                h += 1
    return h


def neighbors(board):
    neigh = []
    for col in range(N):
        for row in range(N):
            if row != board[col]:
                new_board = board.copy()
                new_board[col] = row
                neigh.append(new_board)
    return neigh


# STEEPEST ASCENT 

def steepest_ascent(board):
    steps = 0
    current = board

    while True:
        h_curr = heuristic(current)
        neighs = neighbors(current)
        best = min(neighs, key=heuristic)
        h_best = heuristic(best)

        if h_best >= h_curr:
            return current, steps

        current = best
        steps += 1


# EXPERIMENT 

def run_experiment(trials=50):
    print("Run | StartH -> EndH | Steps | Status")
    print("-" * 48)

    local_minima = 0

    for i in range(1, trials+1):
        board = random_board()
        h_initial = heuristic(board)

        final, steps = steepest_ascent(board)
        h_final = heuristic(final)

        solved = (h_final == 0)
        if not solved:
            local_minima += 1

        status = "Solution" if solved else "Stuck"
        print(f"{i:3} | {h_initial:6} -> {h_final:3} | {steps:5} | {status}")

    print(f"\nTotal local minima observed: {local_minima}")


if __name__ == "__main__":
    run_experiment()