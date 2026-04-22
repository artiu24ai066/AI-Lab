n = 3
start = (3, 3, 0)
goal  = (0, 0, 1)

moves = [(0,1),(0,2),(1,0),(1,1),(2,0)]

def safe(gL, bL):
    gR, bR = n-gL, n-bL
    if gL > 0 and bL > gL:
        return False
    if gR > 0 and bR > gR:
        return False
    return 0 <= gL <= n and 0 <= bL <= n

def successors(state):
    gL, bL, side = state
    result = []

    if side == 0:
        for dg, db in moves:
            ng, nb = gL-dg, bL-db
            if safe(ng, nb):
                result.append((ng, nb, 1))
    else:
        for dg, db in moves:
            ng, nb = gL+dg, bL+db
            if safe(ng, nb):
                result.append((ng, nb, 0))

    return result

def DLS(state, limit, path):
    if state == goal:
        return path
    if limit == 0:
        return None

    for next_state in successors(state):
        if next_state not in path:
            result = DLS(next_state, limit-1, path+[next_state])
            if result is not None:
                return result
    return None

def IDS():
    depth = 0
    while True:
        result = DLS(start, depth, [start])
        if result is not None:
            return result, depth
        depth += 1

solution, depth = IDS()

print("Solution found at depth:", depth)
print("Path:")
for state in solution:
    print(state)
