def floyd_warshall(graph):
    """
    Finds all-pairs shortest paths using the Floyd-Warshall algorithm.
    
    :param graph: 2D list (adjacency matrix) where float('inf') represents no direct edge.
    :return: 2D list containing the shortest distances between every pair of vertices.
    """
    num_vertices = len(graph)
    
    # Create a copy of the graph to store shortest distances
    dist = [row[:] for row in graph]
    
    # Iterate through all vertices as intermediate nodes (k)
    for k in range(num_vertices):
        # Pick all vertices as source (i)
        for i in range(num_vertices):
            # Pick all vertices as destination (j)
            for j in range(num_vertices):
                # If vertex k offers a shorter path from i to j, update dist[i][j]
                if dist[i][k] + dist[k][j] < dist[i][j]:
                    dist[i][j] = dist[i][k] + dist[k][j]
                    
    return dist

# Example Usage:
INF = float('inf')

# Adjacency matrix representation of a 4-vertex directed graph
graph = [
    [0,   3,   INF, 7],
    [8,   0,   2,   INF],
    [5,   INF, 0,   1],
    [2,   INF, INF, 0]
]

shortest_paths = floyd_warshall(graph)

print("Shortest distance matrix:")
for row in shortest_paths:
    print(row)
