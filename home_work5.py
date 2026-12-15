def dijkstra(graph, start):
    distances = {}

    for vertex in graph:
        distances[vertex] = float('inf')

    if start not in graph:
        return distances

    distances[start] = 0
    visited = set()

    while len(visited) < len(graph):
        current = None
        min_distance = float('inf')

        # Вершина з найменшою відстанню
        for vertex in graph:
            if vertex not in visited and distances[vertex] < min_distance:
                min_distance = distances[vertex]
                current = vertex

        if current is None:
            break

        visited.add(current)

        # Сусідні вершини
        for neighbor in graph[current]:
            if neighbor not in distances or neighbor in visited:
                continue

            new_distance = distances[current] + graph[current][neighbor]

            if new_distance < distances[neighbor]:
                distances[neighbor] = new_distance

    return distances


if __name__ == '__main__':
    graph_weighted = {
        'A': {'B': 3, 'C': 6, 'D': 1},
        'B': {'A': 3, 'E': 8},
        'C': {'A': 6, 'D': 4, 'E': 4},
        'D': {'A': 1, 'C': 4, 'E': 12},
        'E': {'B': 8, 'C': 4, 'D': 12}
    }

    start = 'A'

    result = dijkstra(graph_weighted, start)
    print("Найкоротші відстані:", result)

    # Самоперевірка з вершиною E
    result = dijkstra(graph_weighted, 'E')
    print("Найкоротші відстані:", result)

    # Перевірка недосяжної вершини
    disconnected_graph = {
        'A': {'B': 2},
        'B': {'A': 2},
        'C': {}
    }

    result = dijkstra(disconnected_graph, 'A')
    print("Найкоротші відстані:", result)
