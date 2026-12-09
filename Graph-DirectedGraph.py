
class Graph:

    def __init__(self):
        self.graph = {}

    def add_edge(self, v1, v2):
        self.graph.setdefault(v1, [])
        self.graph.setdefault(v2, [])

        self.graph[v1].append(v2)

    def display(self):
        for v in self.graph:
            print(v, "->", self.graph[v])


g = Graph()

g.add_edge("A", "B")
g.add_edge("A", "C")
g.add_edge("B", "D")
g.add_edge("C", "D")

g.display()
