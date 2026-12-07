
class Graph:

    def __init__(self):
        self.graph = {}

    def add_edge(self, v1, v2):
        self.graph.setdefault(v1, []).append(v2)
        self.graph.setdefault(v2, []).append(v1)

    def dfs(self, start, visited=None):

        if visited is None:
            visited = set()

        if start not in visited:
            print(start, end=" ")

            visited.add(start)

            for neighbour in self.graph[start]:
                self.dfs(neighbour, visited)


g = Graph()

g.add_edge("A", "B")
g.add_edge("A", "C")
g.add_edge("B", "D")
g.add_edge("C", "E")

print("DFS Traversal:")

g.dfs("A")
