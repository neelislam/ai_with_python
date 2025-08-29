# heapq implements a min-heap priority queue
import heapq

def best_first_search(graph, start, goal, heuristic):
    
    # Priority queue -> (h(node), node)
    # pq stores tuples, as defined earlier
    pq = [(heuristic[start], start)]

    # to keep track of visited nodes, we created a  visited set
    visited = set()

    # Created a dictionary to record the parent of each node
    parent = {start: None}

# loop continues until the priority queue is empty
    while pq:

# underscore(_) is used here as a throwaway variable-> to ignore the first value in the tuple (as we don't need heuristic value here, we only need that node)
# and pop the node with the lowest heuristic value
        _, node = heapq.heappop(pq)

# if node is visited, we skip it to prevent reprocessing and cycles
        if node in visited:
            continue
# mark's current node as visited
        
        visited.add(node)

        # If goal is reached, backtrack to construct path
        if node == goal:
            path = []

# To reconstruct the path, start from the  goal node and repeatedly move to its parent,
# until we reach to start node
            while node is not None:
                path.append(node)
                node = parent[node]

# Reverse the list as the path is built backwards before returning 
            return path[::-1]

# Explore all neighbors
# get(key, value)
# Here key is the node, and the get function will return its value if it exists.
        for neighbor in graph.get(node, []):

# If a neighbor hasn't been visited, then push it into the priority queue with its 
# heuristic value 
            if neighbor not in visited:
                heapq.heappush(pq, (heuristic[neighbor], neighbor))
                parent[neighbor] = node
# set it's parent as the current node to construct the path again

    return None
# Graph as adjacency list (no weights needed for greedy search)
graph = {
    'A': ['B', 'C', 'D'],
    'B': ['E', 'F'],
    'C': ['G'],
    'D': ['H'],
    'E': [],
    'F': [],
    'G': [],
    'H': []
}

# Heuristic values (lower = closer to goal 'H')
heuristic = {
    'A': 5,
    'B': 3,
    'C': 4,
    'D': 2,
    'E': 7,
    'F': 6,
    'G': 5,
    'H': 0
}

path = best_first_search(graph, 'A', 'H', heuristic)
print("Path found:", path)