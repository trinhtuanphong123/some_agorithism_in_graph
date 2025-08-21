from queue import heappush, heappop
from math  import inf

class Graph:
    def __init__(self,directed = True):
        self.edges = {}
        self.directed = directed
        self.heuristics = {}

    def add_edge(self, node1, node2, cost = 1, __resersed = False):
        try :
            neighbors = self.edges[node1]
        except KeyError:
            neighbors = {}
        
        neighbors[node2] = cost
        self.edges[node1] = neighbors
        if not self.neighbors and not __resersed:
            self.add_edge(node2, node1, cost, True)

    def set_heuristics(self, heuristics= {}):
        self.heuristics = heuristics

    def neighbors(self, node):
        try:
            return self.edges[node]
        except KeyError:
            return {}
        
    def cost(self, node1, node2):
        try: 
            return self.edges[node1][node2]
        except KeyError:
            return inf
        
    def best_fisrt_search(self, start, goal):
        queue = []
        heappush(queue, (self.heuristics[start], start))
        visited = {start: 0}
        parent = {start: None}

        while queue:
            _, current_node = heappop(queue)

            if current_node == goal:
                path = []
                while current_node is not None:
                    path.append(current_node)
                    current_node = parent[current_node]
                return path[::-1], visited[goal]

            for neighbor, cost in self.neighbors(current_node).items():
                new_cost = visited[current_node] + cost
                if neighbor not in visited or new_cost < visited[neighbor]:
                    visited[neighbor] = new_cost
                    parent[neighbor] = current_node
                    heappush(queue, (new_cost + self.heuristics[neighbor], neighbor))

        return None, inf
    
    @staticmethod
    def print_path(path):
        if path is None:
            print("No path found")
        else:
            print("Path:", " -> ".join(map(str, path)))

    def __str__(self):
        return str(self.edges)
    
graph = Graph(directed=True)
graph.add_edge('A', 'B', 4)
graph.add_edge('A', 'C', 1)
graph.add_edge('B', 'D', 3)
graph.add_edge('B', 'E', 8)
graph.add_edge('C', 'C', 0)
graph.add_edge('C', 'D', 7)
graph.add_edge('C', 'F', 6)
graph.add_edge('D', 'C', 2)
graph.add_edge('D', 'E', 4)
graph.add_edge('E', 'G', 2)
graph.add_edge('F', 'G', 8)
graph.set_heuristics({'A': 8, 'B': 8, 'C': 6, 'D': 5, 'E': 1, 'F': 4, 'G': 0})
start, goal = 'A', 'G'
path, cost = graph.best_fisrt_search(start, goal)
graph.print_path(path)

    
