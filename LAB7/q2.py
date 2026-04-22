import random
import math

N = 8


# STATE + HEURISTIC 

def random_board():
    return [random.randint(0, N-1) for _ in range(N)]


def heuristic(board):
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


# FIRST CHOICE

def first_choice(board, max_steps=1000):
    current = board
    steps = 0

    for _ in range(max_steps):
        h_curr = heuristic(current)
        if h_curr == 0:
            break

        col = random.randint(0, N-1)
        row = random.randint(0, N-1)

        if row == current[col]:
            continue

        new_board = current.copy()
        new_board[col] = row

        if heuristic(new_board) < h_curr:
            current = new_board
            steps += 1

    return current, steps


# RANDOM RESTART 

def random_restart(max_restarts=20):
    total_steps = 0

    for _ in range(max_restarts):
        board = random_board()
        final, steps = first_choice(board)
        total_steps += steps

        if heuristic(final) == 0:
            return final, total_steps, True

    return final, total_steps, False


# SIMULATED ANNEALING 

def simulated_annealing(board, max_steps=5000):
    current = board

    for t in range(max_steps):
        T = max(0.01, 1 - t/max_steps)
        h_curr = heuristic(current)

        if h_curr == 0:
            return current, t

        neigh = random.choice(neighbors(current))
        delta = heuristic(neigh) - h_curr

        if delta < 0 or random.random() < math.exp(-delta/T):
            current = neigh

    return current, max_steps
    


# ---------- EXPERIMENT ----------

def run_experiment():
    print("\nFIRST CHOICE - First-Choice Hill Climbing")
    print("Run | StartH -> EndH | Steps | Status")
    print("-" * 48)
    for i in range(1, 51):
        board = random_board()
        final, steps = first_choice(board)
        h_initial = heuristic(board)
        h_final = heuristic(final)
        status = "Solved" if h_final == 0 else "Stuck"
        print(f"{i:3} | {h_initial:6} -> {h_final:3} | {steps:5} | {status}")

    print("\nRANDOM RESTART")
    print("Run | EndH | Steps | Status")
    print("-" * 36)
    for i in range(1, 51):
        final, steps, solved = random_restart()
        h_final = heuristic(final)
        status = "Solved" if solved else "Stuck"
        print(f"{i:3} | {h_final:4} | {steps:5} | {status}")

    print("\nSIMULATED ANNEALING")
    print("Run | StartH -> EndH | Steps | Status")
    print("-" * 48)
    for i in range(1, 51):
        board = random_board()
        final, steps = simulated_annealing(board)
        h_initial = heuristic(board)
        h_final = heuristic(final)
        status = "Solved" if h_final == 0 else "Stuck"
        print(f"{i:3} | {h_initial:6} -> {h_final:3} | {steps:5} | {status}")


if __name__ == "__main__":
    run_experiment()