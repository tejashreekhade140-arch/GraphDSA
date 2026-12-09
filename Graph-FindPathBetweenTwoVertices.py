
class Graph:

    def __init__(self):
        self.graph = {}

    def add_edge(self, a, b):
        self.graph.setdefault(a, []).append(b)
        self.graph.setdefault(b, []).append(a)

    def find_path(self, start, end):

        visited = set()
        stack = [(start, [start])]

        while stack:

            vertex, path = stack.pop()

            if vertex == end:
                print("Path Found:", path)
                return

            if vertex not in visited:
                visited.add(vertex)

                for neighbour in self.graph[vertex]:
                    if neighbour not in visited:
                        stack.append(
                            (neighbour, path + [neighbour])
                        )

        print("No Path Found!")


g = Graph()

g.add_edge("A", "B")
g.add_edge("A", "C")
g.add_edge("B", "D")
g.add_edge("C", "E")
g.add_edge("D", "E")

g.find_path("A", "E")
