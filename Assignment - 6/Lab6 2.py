h = {
    "Boston": 0, "Providence": 50, "Portland": 107, "New York": 215,
    "Philadelphia": 270, "Baltimore": 360, "Syracuse": 260, "Buffalo": 400,
    "Pittsburgh": 470, "Cleveland": 550, "Columbus": 640, "Detroit": 610,
    "Indianapolis": 780, "Chicago": 860
}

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
    "Indianapolis": [("Columbus", 176), ("Chicago", 182)]
}

def a_star(start, goal):
    frontier = [start]
    explored = set()
    parent = {start: None}
    g = {start: 0}
    expanded = []
    while frontier:
        best = frontier[0]
        for s in frontier:
            if g[s] + h[s] < g[best] + h[best]:
                best = s
        frontier.remove(best)
        if best in explored:
            continue
        explored.add(best)
        expanded.append(best)
        if best == goal:
            break
        for nbr, w in graph[best]:
            new_g = g[best] + w
            if nbr not in g or new_g < g[nbr]:
                g[nbr] = new_g
                parent[nbr] = best
                if nbr not in explored and nbr not in frontier:
                    frontier.append(nbr)
    if goal not in explored:
        return None, None, expanded
    path = []
    cur = goal
    while cur is not None:
        path.append(cur)
        cur = parent[cur]
    path.reverse()
    return path, g[goal], expanded

start, goal = "Chicago", "Boston"
path, cost, expanded = a_star(start, goal)
print(expanded)
print(expanded.index(goal))
print(path)
print(cost)
