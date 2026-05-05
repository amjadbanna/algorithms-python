class Graph:
    def __init__(self, size):
        # Initializes the graph.
        # Time Complexity: O(V^2) - Creates a V x V matrix.
        # Space Complexity: O(V^2) - Stores the matrix.
        self.adj_matrix = [[0] * size for _ in range(size)]
        self.size = size
        self.vertex_data = [''] * size

    # Adds a directed edge.
    # Time Complexity: O(1)
    # Space complexity: O(1)    
    def add_edge(self, u, v): 
        if 0 <= u < self.size and 0 <= v < self.size:
            self.adj_matrix[u][v] = 1

    # Function that adds vertex label.
    # time complexity is O(1)
    def add_vertex_data(self, vertex, data):
        if 0 <= vertex < self.size:
            self.vertex_data[vertex] = data

    # Prints the adjacency matrix.
    # Time Complexity: O(V^2) - Iterates through the entire matrix.
    def print_graph(self, num=3):
        print("Adjacency Matrix:")
        header = " " * (num + 1) + " ".join(f"{data:>{num}}" for data in self.vertex_data)
        print(header)
        for i, row in enumerate(self.adj_matrix):
            row_str = " ".join(f"{val:>{num}}" for val in row)
            print(f"{self.vertex_data[i]:>{num}} {row_str}")

    # Finds all possible paths from start to end using DFS.
    # Time Complexity: O(V * E)
    # Space Complexity: O(V * E)
    def find_all_flight_paths(self, start_vertex_data, end_vertex_data):
        # 1. Find indices (Linear search O(V) since vertex_data is a list) and it checks if both start and end vertices exist in the data list first
        if start_vertex_data not in self.vertex_data or end_vertex_data not in self.vertex_data:
            print("Error: One or both airports not found.")
            return []

        start_index = self.vertex_data.index(start_vertex_data)
        end_index = self.vertex_data.index(end_vertex_data)

        all_paths = []
        visited = [False] * self.size
        path = []

        # Inner DFS function to allow clean recursion with shared state
        def dfs(u):
            visited[u] = True
            path.append(u)

            if u == end_index:
                # Found a path: Convert indices to names and store
                all_paths.append([self.vertex_data[i] for i in path])
            else:
                # Explore neighbors
                for v in range(self.size):
                    if self.adj_matrix[u][v] == 1 and not visited[v]:
                        dfs(v)

            # Backtrack: Unmark current node so it can be used in other unique paths
            path.pop()
            visited[u] = False

        dfs(start_index)
        return all_paths


# EXAMPLE USAGE
g = Graph(6)

g.add_vertex_data(0, 'Shanghai')
g.add_vertex_data(1, 'Paris')
g.add_vertex_data(2, 'London')
g.add_vertex_data(3, 'New York')
g.add_vertex_data(4, 'Toronto')
g.add_vertex_data(5, 'Waterloo')

g.add_edge(0, 1)  # Shanghai -> Paris
g.add_edge(0, 2)  # Shanghai -> London
g.add_edge(1, 2)  # Paris -> London
g.add_edge(1, 3)  # Paris -> New York
g.add_edge(2, 3)  # London -> New York
g.add_edge(3, 4)  # New York -> Toronto
g.add_edge(4, 5)  # Toronto -> Waterloo

# Print the adjacency matrix
g.print_graph(8)

# Find and print all paths
print("\nAll possible flight paths from Shanghai to Toronto:")
paths = g.find_all_flight_paths('Shanghai', 'Toronto')
for path in paths:
    print(" -> ".join(path))