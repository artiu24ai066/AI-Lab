# 0 = free, 1 = blocked
grid = [
    [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1],
    [1, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 1],
    [1, 0, 1, 1, 1, 0, 0, 1, 0, 1, 1, 1, 0, 1],
    [1, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 1],
    [1, 0, 1, 0, 1, 1, 1, 1, 1, 1, 0, 1, 0, 1],
    [1, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 1],
    [1, 1, 1, 1, 1, 1, 1, 1, 0, 1, 1, 1, 0, 1],
    [1, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 1],
    [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1],
]
Entry = (5, 1)
Exit  = (1, 12)

class Node:
    def __init__(self, pos, parent=None, cost=0):
        self.pos = pos
        self.parent = parent
        self.cost = cost  

def get_path(node):
    path = []
    while node:
        path.append(node.pos)
        node = node.parent
    path.reverse()
    return path

def pop_min(frontier):
    min_i = 0
    for i in range(1, len(frontier)):
        if frontier[i].cost < frontier[min_i].cost:
            min_i = i
    return frontier.pop(min_i)

def uniform_cost_search(grid, start, goal):
    R = len(grid)
    C = len(grid[0])

    frontier = []
    reached= set()
    best_cost = {}        
    explored = 0

    frontier.append(Node(start, None, 0))
    best_cost[start] = 0

    # U, D, L, R
    moves = [(-1,0), (1,0), (0,-1), (0,1)]

    while frontier:
        curr = pop_min(frontier)
        explored += 1

        if curr.pos == goal:
            return curr, explored

        if curr.pos in reached:
            continue
        reached.add(curr.pos)
        r, c = curr.pos
        for dr, dc in moves:
            nr, nc = r + dr, c + dc

            # boundary
            if nr < 0 or nr >= R or nc < 0 or nc >= C:
                continue
            # wall
            if grid[nr][nc] == 1:
                continue

            nxt = (nr, nc)
            new_cost = curr.cost + 1   

            if nxt not in best_cost or new_cost < best_cost[nxt]:
                best_cost[nxt] = new_cost
                frontier.append(Node(nxt, curr, new_cost))

    return None, explored

if __name__ == "__main__":
    result, explored = uniform_cost_search(grid, Entry, Exit)
    if result:
        path = get_path(result)
        print("UCS Path (row,col):")
        for p in path:
            print(p)
        print("\nTotal steps:", result.cost)
        print("Nodes explored:", explored)
    else:
        print("No path found!")
