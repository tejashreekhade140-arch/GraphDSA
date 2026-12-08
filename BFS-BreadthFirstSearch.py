from collections import deque


class Graph:
    def __init__(self):
        self.graph = {}

    def add_edge(self, v1, v2):
        self.graph.setdefault(v1, []).append(v2)
        self.graph.setdefault(v2, []).append(v1)

    def bfs(self, start):
        visited = set()
        queue = deque([start])

        visited.add(start)

        while queue:
            vertex = queue.popleft()
            print(vertex, end=" ")

            for neighbour in self.graph[vertex]:
                if neighbour not in visited:
                    visited.add(neighbour)
                    queue.append(neighbour)


g = Graph()

g.add_edge("A", "B")
g.add_edge("A", "C")
g.add_edge("B", "D")
g.add_edge("C", "E")

print("BFS Traversal:")
g.bfs("A")