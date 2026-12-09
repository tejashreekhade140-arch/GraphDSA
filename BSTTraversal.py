def bfs(graph, start):
    visited = set()
    queue = [start]

    visited.add(start)

    while queue:
        node = queue.pop(0)

        print(node, end=" ")

        for neighbour in graph[node]:
            if neighbour not in visited:
                visited.add(neighbour)
                queue.append(neighbour)


graph = {
    1: [2, 3],
    2: [1, 4],
    3: [1, 4],
    4: [2, 3]
}

bfs(graph, 1)