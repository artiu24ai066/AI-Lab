from collections import deque

# Graph as adjacency list with step costs (miles)
graph = {
    "Portland": [("Boston", 107)],
    "Boston": [("Syracuse", 312), ("New York", 215), ("Providence", 50)],
    "Providence": [("Boston", 50), ("New York", 181)],
    "New York": [("Syracuse", 254), ("Boston", 215), ("Philadelphia", 97), ("Providence", 181)],
    "Syracuse": [("Buffalo", 150), ("Philadelphia", 253), ("Boston", 312), ("New York", 254)],
    "Philadelphia": [("Pittsburgh", 305), ("Baltimore", 101), ("New York", 97), ("Syracuse", 253)],
    "Baltimore": [("Philadelphia", 101), ("Pittsburgh", 247)],
    "Buffalo": [("Syracuse", 150), ("Detroit", 256), ("Cleveland", 189), ("Pittsburgh", 215)],
    "Pittsburgh": [("Cleveland", 134), ("Columbus", 185), ("Philadelphia", 305), ("Baltimore", 247), ("Buffalo", 215)],
    "Detroit": [("Buffalo", 256), ("Cleveland", 169), ("Chicago", 283)],
    "Cleveland": [("Buffalo", 189), ("Detroit", 169), ("Chicago", 345), ("Columbus", 144), ("Pittsburgh", 134)],
    "Columbus": [("Cleveland", 144), ("Pittsburgh", 185), ("Indianapolis", 176)],
    "Chicago": [("Detroit", 283), ("Cleveland", 345), ("Indianapolis", 182)],
    "Indianapolis": [("Columbus", 176), ("Chicago", 182)],
}

# BFS
def bfs_all_paths(start, goal):
    queue = deque()
    queue.append((start, [start], 0))

    while queue:
        node, path, cost = queue.popleft()

        if node == goal:
            print("Path:", " -> ".join(path), "| Cost:", cost)
            continue

        for neighbor, weight in graph[node]:
            if neighbor not in path:  # avoid cycles
                queue.append((neighbor, path + [neighbor], cost + weight))


# DFS 
def dfs_all_paths(node, goal, path, cost):
    if node == goal:
        print("Path:", " -> ".join(path), "| Cost:", cost)
        return

    for neighbor, weight in graph[node]:
        if neighbor not in path:  # avoid cycles
            dfs_all_paths(neighbor, goal, path + [neighbor], cost + weight)


start = "Syracuse"
end = "Chicago"

print("BFS Paths from Syracuse to Chicago:\n")
bfs_all_paths(start, end)

print("\nDFS Paths from Syracuse to Chicago:\n")
dfs_all_paths(start, end, [start], 0)
