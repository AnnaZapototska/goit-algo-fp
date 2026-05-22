import heapq
import networkx as nx
import matplotlib.pyplot as plt

# Graph representation as an adjacency list with weights

graph = {
    'A': [('B', 4), ('C', 1)],
    'B': [('D', 1), ('E', 5)],
    'C': [('B', 2), ('D', 4)],
    'D': [('E', 1)],
    'E': []
}


# Algorithm Dijkstra
def dijkstra(graph, start):

    # Distance from start to each vertex
    distances = {
        vertex: float('inf')
        for vertex in graph
    }

    distances[start] = 0

    # Binary heap (priority queue) for vertices to explore
    priority_queue = [(0, start)]

    while priority_queue:

        # Get the vertex with the smallest distance
        current_distance, current_vertex = heapq.heappop(priority_queue)

        if current_distance > distances[current_vertex]:
            continue

        for neighbor, weight in graph[current_vertex]:

            distance = current_distance + weight

            if distance < distances[neighbor]:

                distances[neighbor] = distance

                heapq.heappush(
                    priority_queue,
                    (distance, neighbor)
                )

    return distances


start_vertex = 'A'

shortest_paths = dijkstra(graph, start_vertex)

print("Shortest paths from vertex", start_vertex)

for vertex, distance in shortest_paths.items():
    print(f"{vertex}: {distance}")


# Graph visualization

G = nx.DiGraph()

for vertex in graph:

    for neighbor, weight in graph[vertex]:

        G.add_edge(vertex, neighbor, weight=weight)


pos = nx.spring_layout(G)

plt.figure(figsize=(8, 6))

# Heights of vertices
nx.draw_networkx_nodes(
    G,
    pos,
    node_size=2500
)

# Edges with arrows
nx.draw_networkx_edges(
    G,
    pos,
    arrows=True
)

# Labels of vertices
nx.draw_networkx_labels(
    G,
    pos,
    font_size=14,
    font_color='white'
)

# Labels of edges (weights)
edge_labels = nx.get_edge_attributes(G, 'weight')

nx.draw_networkx_edge_labels(
    G,
    pos,
    edge_labels=edge_labels
)

plt.title("Graph for Dijkstra's Algorithm")

plt.axis('off')

plt.show()