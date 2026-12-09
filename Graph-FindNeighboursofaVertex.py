
class Graph:

    def __init__(self):
        self.graph = {}

    def add_edge(self, a, b):
        self.graph.setdefault(a, []).append(b)
        self.graph.setdefault(b, []).append(a)

    def neighbours(self, vertex):
        if vertex in self.graph:
            print("Neighbours:", self.graph[vertex])
        else:
            print("Vertex not found!")


g = Graph()

g.add_edge("A", "B")
g.add_edge("A", "C")
g.add_edge("B", "D")

g.neighbours("A")
g.neighbours("B")
