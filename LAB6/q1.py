# Greedy Best-First and A* search on the city map
# Start: Chicago, Goal: Boston

cities = [
    "Chicago", "Detroit", "Cleveland", "Indianapolis", "Columbus",
    "Pittsburgh", "Buffalo", "Syracuse", "NewYork", "Philadelphia",
    "Baltimore", "Boston", "Providence", "Portland"
]

n = len(cities)

graph = [
    [0,283,345,182,0,0,0,0,0,0,0,0,0,0],
    [283,0,169,0,0,0,256,0,0,0,0,0,0,0],
    [345,169,0,0,144,134,189,0,0,0,0,0,0,0],
    [182,0,0,0,176,0,0,0,0,0,0,0,0,0],
    [0,0,144,176,0,185,0,0,0,0,0,0,0,0],
    [0,0,134,0,185,0,215,0,0,0,247,0,0,0],
    [0,256,189,0,0,215,0,150,0,0,0,0,0,0],
    [0,0,0,0,0,0,150,0,254,253,0,312,0,0],
    [0,0,0,0,0,0,0,254,0,97,0,0,181,0],
    [0,0,0,0,0,305,0,253,97,0,101,215,0,0],
    [0,0,0,0,0,247,0,0,0,101,0,0,0,0],
    [0,0,0,0,0,0,0,312,0,215,0,0,50,107],
    [0,0,0,0,0,0,0,0,181,0,0,50,0,0],
    [0,0,0,0,0,0,0,0,0,0,0,107,0,0]
]

# Heuristic distances to Boston (miles)
heuristic = {
    "Boston": 0,
    "Providence": 50,
    "Portland": 107,
    "New York": 215,
    "Philadelphia": 270,
    "Baltimore": 360,
    "Syracuse": 260,
    "Buffalo": 400,
    "Pittsburgh": 470,
    "Cleveland": 550,
    "Columbus": 640,
    "Detroit": 610,
    "Indianapolis": 780,
    "Chicago": 860
}

class Node:
    def __init__(self, state, parent=None, g=0):
        self.state = state
        self.parent = parent
        self.g = g

def expand(node):
    children = []
    i = cities.index(node.state)
    for j in range(n):
        if graph[i][j] != 0:
            next_city = cities[j]
            new_g = node.g + graph[i][j]
            children.append(Node(next_city, node, new_g))
    return children

def solution(node):
    path = []
    while node is not None:
        path.append(node.state)
        node = node.parent
    return path[::-1]

def greedy_best_first(start, goal):
    frontier = []
    reached = {}
    start_node = Node(start, None, 0)
    frontier.append(start_node)
    reached[start] = start_node

    nodes_explored = 0

    while frontier:
        # select by heuristic only
        frontier.sort(key=lambda x: heuristic.get(x.state, float('inf')))
        node = frontier.pop(0)
        nodes_explored += 1

        if node.state == goal:
            return solution(node), node.g, nodes_explored

        for child in expand(node):
            city = child.state
            # For greedy, if we haven't seen or found cheaper g, add
            if city not in reached or child.g < reached[city].g:
                reached[city] = child
                frontier.append(child)

    return None, None, nodes_explored

def a_star(start, goal):
    frontier = []
    reached = {}
    start_node = Node(start, None, 0)
    frontier.append(start_node)
    reached[start] = start_node

    nodes_explored = 0

    while frontier:
        frontier.sort(key=lambda x: x.g + heuristic.get(x.state, float('inf')))
        node = frontier.pop(0)
        nodes_explored += 1

        if node.state == goal:
            return solution(node), node.g, nodes_explored

        for child in expand(node):
            city = child.state
            if city not in reached or child.g < reached[city].g:
                reached[city] = child
                frontier.append(child)

    return None, None, nodes_explored

if __name__ == '__main__':
    start = 'Chicago'
    goal = 'Boston'

    path_greedy, cost_greedy, explored_greedy = greedy_best_first(start, goal)
    path_astar, cost_astar, explored_astar = a_star(start, goal)

    print('Greedy Best-First:')
    print(' Path:', path_greedy)
    print(' Cost:', cost_greedy)
    print(' Nodes explored:', explored_greedy)
    print()
    print('A* Search:')
    print(' Path:', path_astar)
    print(' Cost:', cost_astar)
    print(' Nodes explored:', explored_astar)
