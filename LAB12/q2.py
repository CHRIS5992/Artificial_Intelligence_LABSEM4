from collections import deque

# Convert grid into dictionary
def create_domains(grid):
    domains = {}
    for r in range(9):
        for c in range(9):
            if grid[r][c] == 0:
                domains[(r, c)] = list(range(1, 10))
            else:
                domains[(r, c)] = [grid[r][c]]
    return domains


# Get all neighbors of a cell
def get_neighbors(r, c):
    neighbors = set()

    # Row and column
    for i in range(9):
        if i != c:
            neighbors.add((r, i))
        if i != r:
            neighbors.add((i, c))

    # 3x3 box
    box_r = (r // 3) * 3
    box_c = (c // 3) * 3

    for i in range(box_r, box_r + 3):
        for j in range(box_c, box_c + 3):
            if (i, j) != (r, c):
                neighbors.add((i, j))

    return neighbors


# Revise function
def revise(domains, xi, xj):
    removed = False
    for x in domains[xi][:]:
        if not any(x != y for y in domains[xj]):
            domains[xi].remove(x)
            removed = True
    return removed


# AC-3 algorithm
def ac3(domains):
    queue = deque()

    # Generate all arcs
    for xi in domains:
        for xj in get_neighbors(*xi):
            queue.append((xi, xj))

    removed_count = 0

    while queue:
        xi, xj = queue.popleft()

        if revise(domains, xi, xj):
            removed_count += 1

            if len(domains[xi]) == 0:
                return False, removed_count

            for xk in get_neighbors(*xi):
                if xk != xj:
                    queue.append((xk, xi))

    return True, removed_count


# Print domain size grid
def print_domain_sizes(domains):
    for r in range(9):
        row = []
        for c in range(9):
            row.append(str(len(domains[(r, c)])))
        print(" ".join(row))


def main():
    grid = [
        [0,0,0,0,0,6,0,0,0],
        [0,5,9,0,0,0,0,0,8],
        [2,0,0,0,0,8,0,0,0],
        [0,4,5,0,0,0,0,0,0],
        [0,0,3,0,0,0,0,0,0],
        [0,0,6,0,0,3,0,5,0],
        [0,0,0,0,0,7,0,0,0],
        [0,0,0,0,0,0,0,0,0],
        [0,0,0,0,5,0,0,0,2]
    ]

    domains = create_domains(grid)

    ok, removed = ac3(domains)

    print("Total values removed:", removed)
    print("\nDomain sizes after AC-3:")
    print_domain_sizes(domains)

    if not ok:
        print("\nAC-3 found inconsistency (unsolvable)")
    elif all(len(domains[cell]) == 1 for cell in domains):
        print("\nSudoku solved completely by AC-3")
    else:
        print("\nAC-3 reduced domains but did not fully solve")


if __name__ == "__main__":
    main()