import heapq

# A* Algorithm for 5x5 Maze Navigation
# 0 = empty tile, 1 = wall/obstruction, 2 = start (A), 3 = reward (R)

# Maze from the given figure
maze = [
    [2, 0, 0, 0, 1],   # Row 0: Start(A) at (0,0), wall at (0,4)
    [0, 1, 0, 0, 3],   # Row 1: wall at (1,1), reward at (1,4)
    [0, 3, 0, 1, 1],   # Row 2: reward at (2,1), walls at (2,3),(2,4)
    [0, 1, 1, 0, 1],   # Row 3: walls at (3,1),(3,2),(3,4)
    [3, 0, 0, 0, 3]    # Row 4: rewards at (4,0),(4,4)
]

ROWS, COLS = 5, 5

# Valid actions: L, R, U, D
ACTIONS = {
    'U': (-1, 0),   # move up
    'D': (1, 0),    # move down
    'L': (0, -1),   # move left
    'R': (0, 1)     # move right
}


def find_positions():
    """Find start and all reward positions in the maze."""
    start = None
    rewards = []
    for i in range(ROWS):
        for j in range(COLS):
            if maze[i][j] == 2:
                start = (i, j)
            elif maze[i][j] == 3:
                rewards.append((i, j))
    return start, rewards


def manhattan_distance(a, b):
    """
    Heuristic function: Manhattan distance.
    Admissible because in a grid with only 4-directional movement (L, R, U, D),
    the minimum moves to reach the goal without obstacles equals the Manhattan
    distance. Obstacles can only increase the actual cost, so h(n) <= true cost.
    """
    return abs(a[0] - b[0]) + abs(a[1] - b[1])


def is_valid(r, c):
    """Check if a cell is within bounds and not a wall."""
    return 0 <= r < ROWS and 0 <= c < COLS and maze[r][c] != 1


def get_actions(path):
    """Convert a path of (row, col) positions into a sequence of actions."""
    action_map = {(-1, 0): 'U', (1, 0): 'D', (0, -1): 'L', (0, 1): 'R'}
    actions = []
    for i in range(1, len(path)):
        dr = path[i][0] - path[i - 1][0]
        dc = path[i][1] - path[i - 1][1]
        actions.append(action_map[(dr, dc)])
    return actions


def astar(start, goal):
    """
    A* Search Algorithm.

    Evaluation function: f(n) = g(n) + h(n)
      - g(n) = actual cost from start to node n (each move costs 1)
      - h(n) = Manhattan distance from n to goal (heuristic estimate)

    Returns: (path, visited_tiles, cost) or (None, visited_tiles, inf)
    """
    counter = 0  # tie-breaker for priority queue
    open_list = []
    h = manhattan_distance(start, goal)
    heapq.heappush(open_list, (h, counter, 0, start, [start]))
    counter += 1

    closed_set = set()
    visited_order = []
    expanded_info = []  # list of tuples: (node, g, h, f) in expansion order
    g_costs = {start: 0}

    while open_list:
        f, _, g, current, path = heapq.heappop(open_list)

        if current in closed_set:
            continue
        closed_set.add(current)
        visited_order.append(current)

        # record g, h, f for the current node (expanded node)
        h_current = manhattan_distance(current, goal)
        expanded_info.append((current, g, h_current, f))

        if current == goal:
            return path, visited_order, g, expanded_info

        for action_name, (dr, dc) in ACTIONS.items():
            nr, nc = current[0] + dr, current[1] + dc
            if is_valid(nr, nc) and (nr, nc) not in closed_set:
                new_g = g + 1  # uniform step cost = 1
                if (nr, nc) not in g_costs or new_g < g_costs[(nr, nc)]:
                    g_costs[(nr, nc)] = new_g
                    h_val = manhattan_distance((nr, nc), goal)
                    new_f = new_g + h_val
                    heapq.heappush(open_list, (new_f, counter, new_g,
                                               (nr, nc), path + [(nr, nc)]))
                    counter += 1

    return None, visited_order, float('inf'), expanded_info


def solve_maze():
    start, rewards = find_positions()

    print("=" * 60)
    print("  A* ALGORITHM FOR MAZE NAVIGATION (Multi-Goal)")
    print("=" * 60)

    print("\nMaze (5x5 matrix):")
    print("  0 = Empty, 1 = Wall, 2 = Start (A), 3 = Reward (R)\n")
    for row in maze:
        print(f"  {row}")

    print(f"\nStart position : {start}")
    print(f"Reward positions: {rewards}")
    print(f"Goals to reach  : {len(rewards)}")

    print("\n--- Heuristic & Evaluation Function ---")
    print("  h(n) = Manhattan Distance = |row1 - row2| + |col1 - col2|")
    print("  Justification: Admissible heuristic because in a grid with")
    print("  4-directional movement, Manhattan distance is the minimum")
    print("  possible cost (never overestimates). It is also consistent")
    print("  since h(n) <= cost(n, n') + h(n') for all successors n'.")
    print()
    print("  f(n) = g(n) + h(n)")
    print("  g(n) = actual path cost from start to n (step cost = 1)")
    print("  h(n) = Manhattan distance from n to goal")

    # Strategy: Greedily go to nearest uncollected reward using A*
    current_pos = start
    remaining = list(rewards)
    total_path = [start]
    all_visited = []
    total_cost = 0
    step_num = 1

    print("\n" + "=" * 60)
    print("  SOLVING: Collecting all rewards using A*")
    print("=" * 60)

    while remaining:
        # Evaluate A* cost to every remaining reward
        best_path = None
        best_visited = None
        best_cost = float('inf')
        best_goal = None
        best_node_info = None

        print(f"\nFrom {current_pos}, evaluating paths to remaining rewards:")
        for reward in remaining:
            path, visited, cost, node_info = astar(current_pos, reward)
            h_val = manhattan_distance(current_pos, reward)
            status = f"cost={cost}" if path else "UNREACHABLE"
            print(f"  -> {reward}: h(start)={h_val}, f(start)={0 + h_val}, "
                  f"actual {status}")
            if path and cost < best_cost:
                best_path = path
                best_visited = visited
                best_cost = cost
                best_goal = reward
                best_node_info = node_info

        if best_path is None:
            print("\n  ERROR: Cannot reach any remaining reward!")
            break

        actions = get_actions(best_path)

        print(f"\n>> Step {step_num}: {current_pos} --> Reward at {best_goal}")
        print(f"   Path taken : {' -> '.join(str(p) for p in best_path)}")
        print(f"   Actions    : {' -> '.join(actions)}")
        print(f"   Path cost  : {best_cost}")
        print(f"   Tiles explored during A* search: {best_visited}")
        if best_node_info:
            print("   Node expansions (in order):")
            for idx, (node, g_val, h_val, f_val) in enumerate(best_node_info, start=1):
                print(f"     {idx:2d}. {node}: g={g_val}, h={h_val}, f={f_val}")

        total_path.extend(best_path[1:])
        all_visited.extend(best_visited)
        total_cost += best_cost
        current_pos = best_goal
        remaining.remove(best_goal)
        step_num += 1

    # Summary
    unique_visited = list(dict.fromkeys(all_visited))
    all_actions = get_actions(total_path)

    print("\n" + "=" * 60)
    print("  FINAL RESULT")
    print("=" * 60)
    print(f"\n  All {len(rewards)} rewards collected!")
    print(f"  The agent can now exit the maze.\n")
    print(f"  Total path cost : {total_cost}")
    print(f"  Complete path   : {' -> '.join(str(p) for p in total_path)}")
    print(f"  Action sequence : {' -> '.join(all_actions)}")
    print(f"  Unique tiles visited during search: {unique_visited}")

    # Maze visualization
    print("\n  Maze Visualization:")
    print("  S = Start | R = Reward | # = Wall | * = Path | . = Empty\n")
    path_set = set(total_path)
    reward_set = set(rewards)
    for i in range(ROWS):
        row_str = "  "
        for j in range(COLS):
            if (i, j) == start:
                row_str += " S "
            elif (i, j) in reward_set:
                row_str += " R "
            elif maze[i][j] == 1:
                row_str += " # "
            elif (i, j) in path_set:
                row_str += " * "
            else:
                row_str += " . "
        print(row_str)
    print()


if __name__ == "__main__":
    solve_maze()
