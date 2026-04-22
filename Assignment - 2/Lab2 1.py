from queue import Queue
def find_blank(state):
    return state.index(0)

def get_neighbors(state, order=("U", "D", "L", "R")):
    blank = find_blank(state)
    r, c = divmod(blank, 3)

    moves = {
        "U": (-1, 0),
        "D": (1, 0),
        "L": (0, -1),
        "R": (0, 1),
    }

    neighbors = []
    for m in order:
        dr, dc = moves[m]
        nr, nc = r + dr, c + dc
        if 0 <= nr < 3 and 0 <= nc < 3:
            nb = nr * 3 + nc
            new_state = list(state)
            new_state[blank], new_state[nb] = new_state[nb], new_state[blank]
            neighbors.append(tuple(new_state))
    return neighbors

def bfs(start, goal, order=("U", "D", "L", "R")):
    q = Queue()
    q.put((start, 0))  # (state, depth)

    seen = set([start])
    explored = 0 

    while not q.empty():
        cur, depth = q.get()
        explored += 1

        if cur == goal:
            return explored - 1, depth 

        for nxt in get_neighbors(cur, order):
            if nxt not in seen:
                seen.add(nxt)
                q.put((nxt, depth + 1))

    return -1, -1

start_state = (
    7, 2, 4,
    5, 0, 6,
    8, 3, 1
)

goal_state = (
    0, 1, 2,
    3, 4, 5,
    6, 7, 8
)

bfs_explored, bfs_cost = bfs(start_state, goal_state)

print("BFS States explored before goal:", bfs_explored, "\nCost (Depth):", bfs_cost)
