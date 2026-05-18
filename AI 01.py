# Depth First Search (DFS) and Breadth First Search (BFS)
# Using an Undirected Graph

from collections import deque

# Undirected graph using adjacency list
graph = {
    'A': ['B', 'C'],
    'B': ['A', 'D', 'E'],
    'C': ['A', 'F'],
    'D': ['B'],
    'E': ['B', 'F'],
    'F': ['C', 'E']
}

# Recursive DFS function
def dfs(graph, node, visited):
    if node not in visited:
        print(node, end=' ')
        visited.add(node)

        for neighbor in graph[node]:
            dfs(graph, neighbor, visited)

# BFS function
def bfs(graph, start):
    visited = set()
    queue = deque()

    visited.add(start)
    queue.append(start)

    while queue:
        node = queue.popleft()
        print(node, end=' ')

        for neighbor in graph[node]:
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(neighbor)

# Driver code
print("Depth First Search (DFS):")
visited = set()
dfs(graph, 'A', visited)

print("\n")

print("Breadth First Search (BFS):")
bfs(graph, 'A')