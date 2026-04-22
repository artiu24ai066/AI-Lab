n = 3
start= (3, 3, 0)   # (Girls_left, Boys_left, BoatSide)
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

    if side == 0:       # boat on left
        for dg, db in moves:
            ng, nb = gL-dg, bL-db
            if safe(ng, nb):
                result.append((ng, nb, 1))

    else:          # boat on right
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

solution = DLS(start, 3, [start])

if solution:
    print("Solution found:")
    print(solution)
else:
    print("No solution within depth 3")
