import random
import itertools

# Distance matrix
dist = [
    [0,10,15,20,25,30,35,40],
    [12,0,35,15,20,25,30,45],
    [25,30,0,10,40,20,15,35],
    [18,25,12,0,15,30,20,10],
    [22,18,28,20,0,15,25,30],
    [35,22,18,28,12,0,40,20],
    [30,35,22,18,28,32,0,15],
    [40,28,35,22,18,25,12,0]
]

n = 8

# Calculate total cost of a path
def cost(path):
    total = 0
    for i in range(len(path)-1):
        total += dist[path[i]][path[i+1]]
    total += dist[path[-1]][path[0]]  # return to start
    return total

# Generate neighbors by swapping two cities
def get_neighbors(path):
    neighbors = []
    for i in range(n):
        for j in range(i+1, n):
            new_path = path[:]
            new_path[i], new_path[j] = new_path[j], new_path[i]
            neighbors.append(new_path)
    return neighbors

# Local Beam Search
def local_beam_search(k, iterations=100):
    # Initialize k random paths
    states = [random.sample(range(n), n) for _ in range(k)]

    for _ in range(iterations):
        all_neighbors = []
        
        for state in states:
            all_neighbors.extend(get_neighbors(state))
        
        # Sort by cost
        all_neighbors.sort(key=cost)
        
        # Keep best k states
        states = all_neighbors[:k]

    best = min(states, key=cost)
    return best, cost(best)

# Run for different k values
for k in [3, 5, 10]:
    path, c = local_beam_search(k)
    print(f"k={k} -> Path: {path} Cost: {c}")