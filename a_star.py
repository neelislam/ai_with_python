from heapq import heappop,heappush
# heapq provides min priority queue

# here taking input: our graph, start node, goal node, list of heuristic values

def a_star(graph, start, goal, heuristic):

# pq is a min-heap, stores (f-score, node)
# f_score = g(x)+h(x)
    
    pq = [(0, start)] # starting node initialized with f(x) = 0
    
    parent = {} # stores parent of each node to reconstruct path

# g_score() keeps track of the shortest distance from the start to each node

# all nodes initialized with infinity, meaning they are unreachable initially
    g_score = {node: float('inf') for node in graph}
    g_score[start] = 0 # for first node

# loop through all the nodes until all nodes are explored
# or goal node is found
    while pq:

# underscore(_) is used here as a throwaway variable to ignore the first value in the tuple
# heappop removes and returns the smallest element (lowest f-score) from pq
# equivalent code:
# min_node = heappop(pq)
# current = min_node[1]
        _, current = heappop(pq)
        
        if current == goal:
            path = [] #stores shortest path
            cost = g_score[goal]  # shortest path cost

# trace back path from goal to start using parent
            
            while current in parent:
                path.append(current)
                current = parent[current]
            path.append(start)
# reverse path [::-1] to get the correct order
            return path[::-1], cost

# Iterate through all neighboring nodes and corresponding edge costs.
        
        for neighbor, cost in graph[current].items():

#cost to reach neighbor from current node  
            tentative_g = g_score[current] + cost
            if tentative_g < g_score[neighbor]:

# Update both score and neighbor node from dictionary if new path is shorter
                parent[neighbor] = current
                g_score[neighbor] = tentative_g
                heappush(pq, (tentative_g + heuristic.get(neighbor), neighbor))
# heappush() inserts an element into pq which is a min heap.
# if neighbor does not exist in heuristic, it defaults to float('inf') 
    return None, float('inf')  # No path found

# Example usage
graph = {
    'S': {'B': 1, 'C': 11},
    'B': {'S': 1, 'C': 2, 'D': 5},
    'C': {'S': 11, 'B': 2, 'D': 1},
    'D': {'B': 5, 'C': 1, 'E': 5},
    'E': {'C': 2, 'B': 3}
}

heuristic = {'S': 7, 'B': 6, 'C': 2, 'D': 2, 'E': 0}  

path, cost = a_star(graph, 'S', 'E', heuristic)
print("Shortest path:", path)
print("Path cost:", cost)