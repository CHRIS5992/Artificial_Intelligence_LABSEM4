
locations = [
    "Entry",                  
    "Hallway",       
    "Room", 
    "Exit"                    
]

n = len(locations)

graph = [
    [0, 1, 0, 0],  # Entry connects to Hallway
    [1, 0, 1, 1],  # Hallway connects to Entry and Exit and Room
    [0, 1, 0, 0],  # Room connects to Hallway 
    [0, 1,0, 0]   # Exit connects to Hallway
]

class Node:
    def __init__(self, state, parent=None, cost=0):
        self.state = state
        self.parent = parent
        self.cost = cost

def expand(node):
    children = []
    i = locations.index(node.state)
    for j in range(n):
        if graph[i][j] != 0:
            loc = locations[j]
            cost = node.cost + graph[i][j]
            children.append(Node(loc, node, cost))
    return children

def get_path(node):
    path = []
    while node:
        path.append(node.state)
        node = node.parent
    return path[::-1]


def BEST_FIRST_SEARCH(start, goal):
    startNode = Node(start, None, 0)
    frontier = [startNode]
    reached = {start: startNode}
    nodes_explored = 0

    while frontier:
        frontier.sort(key=lambda x: x.cost)
        node = frontier.pop(0)
        nodes_explored += 1

        if node.state == goal:
            return get_path(node), node.cost, nodes_explored

        for child in expand(node):
            s = child.state
            if s not in reached or child.cost < reached[s].cost:
                reached[s] = child
                frontier.append(child)

    return None, 0, nodes_explored


path, total_cost, explored = BEST_FIRST_SEARCH("Entry", "Exit")

print("Evacuation Path:", path)
print("Total Cost:", total_cost)
print("Nodes explored:", explored)