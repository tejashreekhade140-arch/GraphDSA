
class Graph:

    def __init__(self):
        self.graph = {}

    def add_edge(self, a, b):
        self.graph.setdefault(a, []).append(b)
        self.graph.setdefault(b, []).append(a)

    def count_vertices(self):
        print("Total Vertices:", len(self.graph))

    def count_edges(self):
        total = 0

        for v in self.graph:
            total += len(self.graph[v])

        print("Total Edges:", total // 2)


g = Graph()

g.add_edge("A", "B")
g.add_edge("A", "C")
g.add_edge("B", "D")
g.add_edge("C", "D")

g.count_vertices()
g.count_edges()
