# A* Algorithm Implementation for Path Finding

import heapq

# Graph represented as adjacency list
graph = {
    'A': [('B', 1), ('C', 3)],
    'B': [('A', 1), ('D', 3), ('E', 6)],
    'C': [('A', 3), ('F', 5)],
    'D': [('B', 3)],
    'E': [('B', 6), ('F', 2)],
    'F': [('C', 5), ('E', 2)]
}

# Heuristic values (estimated cost to goal)
heuristic = {
    'A': 7,
    'B': 6,
    'C': 4,
    'D': 3,
    'E': 2,
    'F': 0
}

# A* Algorithm
def a_star(graph, start, goal):
    priority_queue = []
    heapq.heappush(priority_queue, (0, start))

    came_from = {}
    cost_so_far = {}

    came_from[start] = None
    cost_so_far[start] = 0

    while priority_queue:
        current_priority, current = heapq.heappop(priority_queue)

        if current == goal:
            break

        for neighbor, cost in graph[current]:
            new_cost = cost_so_far[current] + cost

            if neighbor not in cost_so_far or new_cost < cost_so_far[neighbor]:
                cost_so_far[neighbor] = new_cost
                priority = new_cost + heuristic[neighbor]
                heapq.heappush(priority_queue, (priority, neighbor))
                came_from[neighbor] = current

    # Reconstruct path
    path = []
    node = goal

    while node is not None:
        path.append(node)
        node = came_from[node]

    path.reverse()

    return path, cost_so_far[goal]

# Driver code
start_node = 'A'
goal_node = 'F'

path, cost = a_star(graph, start_node, goal_node)

print("Shortest Path:", " -> ".join(path))
print("Total Cost:", cost)