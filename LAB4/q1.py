# List of cities.
# The index of each city is used directly in the adjacency matrix.
cities = [
    "Chicago", "Detroit", "Cleveland", "Indianapolis", "Columbus",
    "Pittsburgh", "Buffalo", "Syracuse", "NewYork", "Philadelphia",
    "Baltimore", "Boston", "Providence", "Portland"
]

n = len(cities)

# Adjacency matrix representing distances between cities.
# A value of 0 means there is no direct connection.
graph = [
    [0,283,345,182,0,0,0,0,0,0,0,0,0,0],
    [283,0,169,0,0,0,256,0,0,0,0,0,0,0],
    [345,169,0,0,144,134,189,0,0,0,0,0,0,0],
    [182,0,0,0,176,0,0,0,0,0,0,0,0,0],
    [0,0,144,176,0,185,0,0,0,0,0,0,0,0],
    [0,0,134,0,185,0,215,0,0,305,247,0,0,0],
    [0,256,189,0,0,215,0,150,0,0,0,0,0,0],
    [0,0,0,0,0,0,150,0,254,253,0,312,0,0],
    [0,0,0,0,0,0,0,254,0,97,0,0,181,0],
    [0,0,0,0,0,305,0,253,97,0,101,215,0,0],
    [0,0,0,0,0,247,0,0,0,101,0,0,0,0],
    [0,0,0,0,0,0,0,312,0,215,0,0,50,107],
    [0,0,0,0,0,0,0,0,181,0,0,50,0,0],
    [0,0,0,0,0,0,0,0,0,0,0,107,0,0]
]

class Node:
    def __init__(self, state, parent=None, cost=0):
        self.state = state
        self.parent = parent
        self.cost = cost

def expand(node):
    children = []
    i = cities.index(node.state)

    for j in range(n):
        if graph[i][j] != 0:
            next_city = cities[j]
            new_cost = node.cost + graph[i][j]
            children.append(Node(next_city, node, new_cost))

    return children


def solution(node):
    path = []
    while node is not None:
        path.append(node.state)
        node = node.parent
    return path[::-1]

def BEST_FIRST_SEARCH(start, goal):
    frontier = []
    reached = {}

    start_node = Node(start, None, 0)
    frontier.append(start_node)
    reached[start] = start_node

    nodes_explored = 0

    while frontier:
        # Nodes are selected purely based on lowest path cost
        frontier.sort(key=lambda x: x.cost)
        node = frontier.pop(0)
        nodes_explored += 1

        if node.state == goal:
            return solution(node), node.cost, nodes_explored

        for child in expand(node):
            city = child.state

            if city not in reached or child.cost < reached[city].cost:
                reached[city] = child
                frontier.append(child)

    return None, None, nodes_explored

path, cost, explored = BEST_FIRST_SEARCH("Syracuse", "Chicago")

print("Path:", path)
print("Cost:", cost)
print("Nodes explored:", explored)
