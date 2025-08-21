from queue import heappop, heappush
from math import inf

class Graph:
    def __init__(self, directed = True):
        self.edges = {}
        self.directed = directed
    
    def add_edges(self, node1, node2, cost = 1, __reserve = False):
        try : 
            neighbors = self.edges[node1]
        except KeyError: 
            neighbors = {}

        neighbors[node2] = cost
        self.edges[node1] = neighbors
        if not self.directed and not __reserve:
            self.add_edges(node2, node1, cost, True)

    
    def neighbors(self, node):
        try:
            return self.edges[node]
        except KeyError:
            return []
        
    
    def cost(self, node1,node2):
        try:
            return self.edges[node1][node2]
        except KeyError:
            return inf
        
    def uniform_cost_search(self, start, goal):
        queue = []
        heappush(queue, (0, start))
        visited = {start: 0}
        parent = {start: None}

        while queue:
            current_cost, current_node = heappop(queue)

            if current_node == goal:
                path = []
                while current_node is not None:
                    path.append(current_node)
                    current_node = parent[current_node]
                return path[::-1], visited[goal]

            for neighbor, cost in self.neighbors(current_node).items():
                new_cost = current_cost + cost
                if neighbor not in visited or new_cost < visited[neighbor]:
                    visited[neighbor] = new_cost
                    parent[neighbor] = current_node
                    heappush(queue, (new_cost, neighbor))

        return None, inf
    
    def print_path(self, path):
        if path is None:
            print("No path found.")
        else:
            print("Path:", " -> ".join(map(str, path)))
            print("Total cost:", sum(self.cost(path[i], path[i + 1]) for i in range(len(path) - 1)))

    def __str__(self):
        return str(self.edges)
    
    
graph = Graph(directed=True)
graph.add_edges('A', 'B', 1)
graph.add_edges('A', 'C', 4)        
graph.add_edges('B', 'D', 3)
graph.add_edges('B', 'E', 8)
graph.add_edges('C', 'C', 0)
graph.add_edges('C', 'D', 7)
graph.add_edges('C', 'F', 6)
graph.add_edges('D', 'C', 2)
graph.add_edges('D', 'E', 4)
graph.add_edges('E', 'G', 2)
graph.add_edges('F', 'G', 8)
start, goal = 'A', 'G'
    
path, cost = graph.uniform_cost_search(start, goal)
graph.print_path(path)
    