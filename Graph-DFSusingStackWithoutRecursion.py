
class Graph:

    def __init__(self):
        self.graph = {}

    def add_edge(self, a, b):
        self.graph.setdefault(a, []).append(b)
        self.graph.setdefault(b, []).append(a)

    def dfs(self, start):

        visited = set()
        stack = [start]

        while stack:

            vertex = stack.pop()

            if vertex not in visited:
                print(vertex, end=" ")
                visited.add(vertex)

                for neighbour in reversed(self.graph[vertex]):
                    if neighbour not in visited:
                        stack.append(neighbour)


g = Graph()

g.add_edge("A", "B")
g.add_edge("A", "C")
g.add_edge("B", "D")
g.add_edge("C", "E")

print("DFS:")
g.dfs("A")
