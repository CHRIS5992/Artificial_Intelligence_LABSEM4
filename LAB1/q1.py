from collections import defaultdict, deque


class Graph:
    def __init__(self):
        self.adj = defaultdict(list)

    def add_edge(self, u, v, w):
        self.adj[u].append((v, w))
        self.adj[v].append((u, w))

    def bfs_min_paths(self, start, end):
        q = deque([([start], 0)])
        ans = []
        shortest_len = float("inf")

        while q:
            path, cost = q.popleft()
            if len(path) > shortest_len:
                continue

            node = path[-1]
            if node == end:
                shortest_len = len(path)
                ans.append((path, cost))
                continue

            for nxt, wt in self.adj[node]:
                if nxt not in path:
                    q.append((path + [nxt], cost + wt))

        return ans

    def bfs_all_paths(self, start):
        q = deque([([start], 0)])
        ans = []

        while q:
            path, cost = q.popleft()
            node = path[-1]
            ans.append((path, cost))

            for nxt, wt in self.adj[node]:
                if nxt not in path:
                    q.append((path + [nxt], cost + wt))

        return ans

    def dfs_all_paths(self, start, end):
        ans = []

        def go(node, path, cost, used):
            if node == end:
                ans.append((path[:], cost))
                return

            used.add(node)
            for nxt, wt in self.adj[node]:
                if nxt not in used:
                    path.append(nxt)
                    go(nxt, path, cost + wt, used)
                    path.pop()
            used.remove(node)

        go(start, [start], 0, set())
        return ans


if __name__ == "__main__":
    g = Graph()

    edges = [
        ("Syracuse", "Buffalo", 150),
        ("Syracuse", "Boston", 312),
        ("Syracuse", "New York", 254),
        ("Syracuse", "Pittsburgh", 253),
        ("Syracuse", "Portland", 107),
        ("Buffalo", "Detroit", 256),
        ("Buffalo", "Cleveland", 189),
        ("Buffalo", "Pittsburgh", 215),
        ("Detroit", "Cleveland", 169),
        ("Detroit", "Chicago", 283),
        ("Cleveland", "Chicago", 345),
        ("Cleveland", "Columbus", 144),
        ("Cleveland", "Pittsburgh", 134),
        ("Columbus", "Pittsburgh", 185),
        ("Columbus", "Indianapolis", 176),
        ("Indianapolis", "Chicago", 182),
        ("Pittsburgh", "Philadelphia", 305),
        ("Pittsburgh", "Baltimore", 247),
        ("Philadelphia", "Baltimore", 101),
        ("Philadelphia", "New York", 97),
        ("New York", "Providence", 181),
        ("New York", "Boston", 215),
        ("Providence", "Boston", 50),
        ("Portland", "Boston", 107),
    ]
    for u, v, w in edges:
        g.add_edge(u, v, w)

    start = "Syracuse"
    end = "Chicago"

    print("MIN PATHS (BFS) =")
    for path, cost in g.bfs_min_paths(start, end):
        print(" -> ".join(path), f"| Cost = {cost} miles")

    print("\nALL PATHS (BFS) =")
    for path, cost in g.bfs_all_paths(start):
        print(" -> ".join(path), f"| Cost = {cost} miles")

    print("\nALL PATHS (DFS) =")
    for path, cost in g.dfs_all_paths(start, end):
        print(" -> ".join(path), f"| Cost = {cost} miles")