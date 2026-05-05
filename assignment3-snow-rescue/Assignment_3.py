# NAME : Amjad Albanna //
# ID : 9007200 
# Assignment 3: Snow Rescue System 

# Part A binary Search Tree for Stations

class TreeNode:
    def __init__(self, station_id):
        self.station_id = station_id
        self.left = None
        self.right = None

class StationBST:
    def __init__(self):
        self.root = None
    
    def insert(self, station_id):
        # Time: O(H) because we traverse down the height of the tree to find the correct spot
        if self.root is None:
            self.root = TreeNode(station_id)
            return

        current = self.root
        while True:
            if station_id < current.station_id:
                if current.left is None:
                    current.left = TreeNode(station_id)
                    break # Inserted, exit loop
                current = current.left
            elif station_id > current.station_id:
                if current.right is None:
                    current.right = TreeNode(station_id)
                    break # Inserted, exit loop
                current = current.right
            else:
                # Duplicate value, do nothing or update logic
                break
    
    def find(self, station_id):
        current = self.root
        while current is not None:
            if station_id == current.station_id:
                return True
            elif station_id < current.station_id:
                current = current.left
            else:
                current = current.right
        return False
    
    def delete(self, station_id):
        # Time: O(h), Space: O(h)
        self.root = self._delete_helper(self.root, station_id)
    
    def _delete_helper(self, node, station_id):
        if node is None:
            return None
        
        if station_id < node.station_id:
            node.left = self._delete_helper(node.left, station_id)
        elif station_id > node.station_id:
            node.right = self._delete_helper(node.right, station_id)
        else:
            # Found node to delete
            if node.left is None and node.right is None:
                return None
            if node.left is None:
                return node.right
            if node.right is None:
                return node.left
            
            # Node has two children - find successor
            min_node = self._find_min(node.right)
            node.station_id = min_node.station_id
            node.right = self._delete_helper(node.right, min_node.station_id)
        
        return node
    
    def _find_min(self, node):
        while node.left is not None:
            node = node.left
        return node
    
    def in_order(self):
        result = []
        stack = []
        current = self.root
    
        while current or stack:
            # Go as far left as possible
            while current:
                stack.append(current)
                current = current.left
            
            # Pop the top node and process it
            current = stack.pop()
            result.append(current.station_id)
        
            # Go right
            current = current.right
        
        return result
    
    def nearest_ge(self, target_id):
        # Time: O(n), Space: O(n) - gets all stations then binary search
        stations = self.in_order()
        if not stations:
            return None
        
        # Binary search for smallest value >= target
        left, right = 0, len(stations) - 1
        result = None
        
        while left <= right:
            mid = (left + right) // 2
            if stations[mid] >= target_id:
                result = stations[mid]
                right = mid - 1
            else:
                left = mid + 1
        
        return result


# PART B: Hash Table for Building Catalog

class BuildingTable:
    def __init__(self, initial_capacity=10):
        self.capacity = initial_capacity
        self.buckets = [[] for _ in range(self.capacity)]
        self.size = 0
    
    def _hash_function(self, code):
        return hash(code) % self.capacity
    
    def put(self, code, info):
        # # Time: Worst case O(n) if all keys collide
        index = self._hash_function(code)
        bucket = self.buckets[index]
        
        # Check if code exists (update case)
        for i, (key, value) in enumerate(bucket):
            if key == code:
                bucket[i] = (code, info)
                return
        
        # Add new entry
        bucket.append((code, info))
        self.size += 1
        
        # Resize if needed
        if self.load_factor() > 0.7:
            self._resize()
    
    def get(self, code):
        # Time: Worst O(n)
        index = self._hash_function(code)
        bucket = self.buckets[index]
        
        for key, value in bucket:
            if key == code:
                return value
        return None
    
    def remove(self, code):
        # Time: O(n)
        index = self._hash_function(code)
        bucket = self.buckets[index]
        
        for i, (key, value) in enumerate(bucket):
            if key == code:
                bucket.pop(i)
                self.size -= 1
                return True
        return False
    
    def load_factor(self):
        # Time: O(1)
        return self.size / self.capacity
    
    def _resize(self):
        # Time: O(n), Space: O(n) 
        old_buckets = self.buckets
        self.capacity *= 2
        self.buckets = [[] for _ in range(self.capacity)]
        self.size = 0
        
        for bucket in old_buckets:
            for code, info in bucket:
                self.put(code, info)


# PART C: District Network Graph

class DistrictGraph:
    def __init__(self, nodes):
        self.nodes = nodes
        self.n = len(nodes)
        self.node_to_index = {node: i for i, node in enumerate(nodes)}
        self.matrix = [[0 for _ in range(self.n)] for _ in range(self.n)]
    
    def add_edge(self, u, v):
        # Time: O(1)
        if u not in self.node_to_index or v not in self.node_to_index:
            return
        i = self.node_to_index[u]
        j = self.node_to_index[v]
        self.matrix[i][j] = 1
        self.matrix[j][i] = 1
    
    def remove_edge(self, u, v):
        # Time: O(1)
        if u not in self.node_to_index or v not in self.node_to_index:
            return
        i = self.node_to_index[u]
        j = self.node_to_index[v]
        self.matrix[i][j] = 0
        self.matrix[j][i] = 0
    
    def bfs_shortest_path(self, src, dst):
        # Time: O(V^2) because we scan the adjacency matrix row for every node.
        # Space: O(V) to store the visited list, parent list, and queue.

        # Validate the inputs given
        if src not in self.node_to_index or dst not in self.node_to_index:
            return None
        
        if src == dst:
            return [src]
        
        src_idx = self.node_to_index[src]
        dst_idx = self.node_to_index[dst]
        
        # Setup BFS Structures
        visited = [False] * self.n
        parent = [None] * self.n
        queue = [src_idx]
        visited[src_idx] = True
        
        # 3. The BFS Loop
        while queue:
            current = queue.pop(0) # Dequeue the current node
            
            # If we found the destination, stop and rebuild path
            if current == dst_idx:
                # Build path
                path = []
                idx = dst_idx
                while idx is not None:
                    path.append(self.nodes[idx])
                    idx = parent[idx]
                path.reverse()
                return path
            
            # Check all neighbors in the adjacency matrix
            for neighbor in range(self.n):
                if self.matrix[current][neighbor] == 1 and not visited[neighbor]:
                    visited[neighbor] = True
                    parent[neighbor] = current
                    queue.append(neighbor)
        
        return None
    
    def dfs_component_count(self):
        # Time: O(n^2), Space: O(n) - DFS counts connected components
        visited = [False] * self.n
        count = 0
        
        for i in range(self.n):
            if not visited[i]:
                self._dfs_helper(i, visited)
                count += 1
        
        return count
    
    def _dfs_helper(self, node_idx, visited):
        visited[node_idx] = True
        for neighbor in range(self.n):
            if self.matrix[node_idx][neighbor] == 1 and not visited[neighbor]:
                self._dfs_helper(neighbor, visited)


# PART D: Dispatch Route Function

def dispatch_route(building_code, target_station_hint, building_table, station_bst, district_graph):
    # Time: O(n²), Space: O(n) - combines all data structures
    
    # Step 1: Find building
    building_info = building_table.get(building_code)
    if building_info is None:
        return {"status": "ERROR", "message": f"Building {building_code} not found"}  
    
    building_name = building_info["name"]
    building_district = building_info["district"]
    
    # Step 2: Find station
    station = station_bst.nearest_ge(target_station_hint)
    if station is None:
        all_stations = station_bst.in_order()
        if not all_stations:
            return {"status": "ERROR", "message": "No stations available"}
        station = all_stations[-1]
    
    # Step 3: Map station to district
    # Map station directly to district string
    station_district = "D" + str((station % len(district_graph.nodes)) + 1)
    
    # Step 4: Find path
    path = district_graph.bfs_shortest_path(station_district, building_district)
    
    # Step 5: Check if unreachable
    components = district_graph.dfs_component_count()
    
    if path is None:
        if components > 1:
            return {"status": "UNREACHABLE"}
        else:
            return {"status": "ERROR", "message": "No path found"}
    
    return {
        "building": building_name,
        "from_station": station,
        "path": path
    }


# TESTING

def test_part_a():
    print("\nPart A: BST")
    bst = StationBST()
    stations = [42, 18, 64, 7, 29, 50, 71]
    
    for s in stations:
        bst.insert(s)
    
    print("In-order:", bst.in_order())
    print("Find 42:", bst.find(42))
    print("Find 99:", bst.find(99))
    print("Nearest >= 30:", bst.nearest_ge(30))
    
    bst.delete(29)
    print("After delete 29:", bst.in_order())
    
    return bst


def test_part_b():
    print("\nPart B: Hash Table")
    ht = BuildingTable()
    
    buildings = {
        "H-120": {"name": "Hillcrest Seniors Home", "district": "D3"},
        "M-005": {"name": "Mapleview Mall", "district": "D1"},
        "U-404": {"name": "University Arena", "district": "D2"},
        "W-902": {"name": "Winter Operations Depot", "district": "D4"}
    }
    
    for code, info in buildings.items():
        ht.put(code, info)
    
    print("Get H-120:", ht.get("H-120"))
    print("Load factor:", ht.load_factor())
    print("Remove M-005:", ht.remove("M-005"))
    
    ht.put("M-005", buildings["M-005"])
    return ht


def test_part_c():
    print("\nPart C: Graph ")
    graph = DistrictGraph(["D1", "D2", "D3", "D4"])
    
    graph.add_edge("D1", "D2")
    graph.add_edge("D2", "D3")
    graph.add_edge("D3", "D4")
    
    print("Path D1 to D3:", graph.bfs_shortest_path("D1", "D3"))
    print("Components:", graph.dfs_component_count())
    
    graph.remove_edge("D2", "D3")
    print("After removing D2-D3:")
    print("Path D1 to D4:", graph.bfs_shortest_path("D1", "D4"))
    print("Components:", graph.dfs_component_count())
    
    graph.add_edge("D2", "D3")
    return graph


def test_part_d():
    print("\nPART D: DISPATCH ")
    
    bst = StationBST()
    for s in [42, 18, 64, 7, 29, 50, 71]:
        bst.insert(s)
    
    ht = BuildingTable()
    buildings = {
        "H-120": {"name": "Hillcrest Seniors Home", "district": "D3"},
        "M-005": {"name": "Mapleview Mall", "district": "D1"},
        "U-404": {"name": "University Arena", "district": "D2"},
        "W-902": {"name": "Winter Operations Depot", "district": "D4"}
    }
    for code, info in buildings.items():
        ht.put(code, info)
    
    graph = DistrictGraph(["D1", "D2", "D3", "D4"])
    graph.add_edge("D1", "D2")
    graph.add_edge("D2", "D3")
    graph.add_edge("D3", "D4")
    
    result = dispatch_route("U-404", 30, ht, bst, graph)
    print("Dispatch U-404:", result)
    
    graph.remove_edge("D2", "D3")
    result = dispatch_route("U-404", 30, ht, bst, graph)
    print("When disconnected:", result)

def run_custom_scenario():
    print(" Custom Scenario ")
    
    # 1. Custom Stations (Different IDs)
    print("1. Creating Custom Stations...")
    my_bst = StationBST()
    # Using IDs: 100, 55, 200, 10
    for s in [100, 55, 200, 10]: 
        my_bst.insert(s)
    print("   Stations in-order:", my_bst.in_order())
        
    # 2. Custom Buildings (Different Code/Name)
    print("2. Setting up Custom Buildings...")
    my_ht = BuildingTable()
    # adding a 'Zombie Shelter' in District 1
    my_ht.put("Z-999", {"name": "Zombie Shelter", "district": "D1"}) 
    print("   Added Z-999: Zombie Shelter in D1")
    
    # 3. Custom Graph (3 Nodes only)
    print("3. Setting up Custom City Graph...")
    my_graph = DistrictGraph(["D1", "D2", "D3"])
    my_graph.add_edge("D1", "D2") # D1 connected to D2
    # D2 is NOT connected to D3 (Simulating a closed bridge)
    print("   Edges: D1-D2 (D3 is isolated)")
    
    # 4. Run Dispatch
    # Target Hint: 50. 
    # Logic: Nearest station >= 50 is 55.
    # Station 55 mapping: 55 % 3 (districts) + 1 = District 2.
    # Route: Start at D2, Go to D1 (Zombie Shelter).
    print("\n4. Running Dispatch for 'Z-999' with hint 50...")
    res = dispatch_route("Z-999", 50, my_ht, my_bst, my_graph)
    print(f"   Result: {res}")


def main():
    print("SNOW RESCUE SYSTEM - Assignment 3")
    test_part_a()
    test_part_b()
    test_part_c()
    test_part_d()   


if __name__ == "__main__":
    main()
    run_custom_scenario()

"""
PART E: COMPLEXITY ANALYSIS & REFLECTION

Binary search tree Operations:
- insert(id): Time O(h), Space O(1) - h is height, O(log n) balanced, O(n) worst
- find(id): Time O(h), Space O(1)
- delete(id): Time O(h), Space O(h) for recursion
- in_order(): Time O(n), Space O(n) - must visit all nodes
- nearest_ge(): Time O(n + log n), Space O(n) - in_order + binary search

Hash Table Operations:
- put/get/remove: Average O(1), Worst O(n) when all keys collide
- load_factor(): Time O(1)
- Effect of load factor: Keeping it ≤0.7 maintains O(1) average performance
- Resizing: Time O(n), happens infrequently so amortized O(1)

Graph Operations (Adjacency Matrix):
- add_edge/remove_edge: Time O(1), direct index access
- bfs_shortest_path(): Time O(V²), Space O(V) - must scan matrix rows
- dfs_component_count(): Time O(V²), Space O(V) for recursion

Reason for Choosing those certain methods:
- BST: Maintains sorted stations, enables efficient nearest_ge queries
- Hash Table: O(1) building lookups by code, perfect for fast resolution
- Adjacency Matrix: Simple for dense graphs, O(1) edge operations
- BFS: Guarantees shortest path for unweighted graphs
- DFS: Efficiently finds connected components
"""