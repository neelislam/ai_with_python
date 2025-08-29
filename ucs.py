import heapq   # heapq provides a priority queue (min-heap)

def ucs(graph, start, goal):
    #  Priority queue stores tuples: (current_cost, current_node)
    # Initially we start with (0, start_node)
    pq = [(0, start)]

    #  Parent dictionary helps reconstruct the path later
    # Example: parent[B] = A means we reached B from A
    parent = {start: None}

    #  best_cost keeps track of the minimum cost found so far to reach each node
    # At the beginning, cost to reach start node = 0
    best_cost = {start: 0}
    
    #  Keep running until the priority queue is empty
    while pq:
        # Pop the node with the smallest cost so far
        cost, node = heapq.heappop(pq)
        
        #  If the current node is the goal, reconstruct the path
        if node == goal:
            path = []
            # Walk backwards from goal → start using parent dictionary
            while node is not None:
                path.append(node)
                node = parent[node]
            # Reverse the path since we built it backwards
            return path[::-1], cost
        
        #  Expand neighbors of the current node
        for neighbor, weight in graph.get(node, []):
            new_cost = cost + weight   # Cost to reach neighbor through current path
            
            #  If this is the first time visiting neighbor OR
            # we found a cheaper path to this neighbor
            if neighbor not in best_cost or new_cost < best_cost[neighbor]:
                best_cost[neighbor] = new_cost     # Update best cost
                parent[neighbor] = node            # Record parent
                heapq.heappush(pq, (new_cost, neighbor))  # Push neighbor into pq
    
    #  If no path is found, return None and infinity
    return None, float("inf")



graph = {
    'A': [('K', 3), ('F', 4), ('B', 2)],  # From A, edges: A→K(3), A→F(4), A→B(2)
    'B': [('D', 3), ('K', 2)],            # From B, edges: B→D(3), B→K(2)
    'K': [('F', 2), ('D', 5)],            # From K, edges: K→F(2), K→D(5)
    'F': [('D', 1)],                      # From F, edge: F→D(1)
    'D': []                               # D has no outgoing edges
}

# Run UCS from A to D
path, cost = ucs(graph, 'A', 'D')
print("Path:", path)   # Expected: ['A', 'F', 'D'] or ['A', 'B', 'D']
print("Cost:", cost)   # Expected: 5
