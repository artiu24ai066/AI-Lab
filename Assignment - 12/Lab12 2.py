grid = [
[0,0,0,0,0,6,0,0,0],
[0,5,9,0,0,0,0,0,8],
[2,0,0,0,0,8,0,0,0],
[0,4,5,0,0,0,0,0,0],
[0,0,3,0,0,0,0,0,0],
[0,0,6,0,0,3,0,5,0],
[0,0,0,0,0,7,0,0,0],
[0,0,0,0,0,0,0,0,0],
[0,0,0,0,5,0,0,0,2]
]
domains = {}

for r in range(9):
    for c in range(9):
        if grid[r][c] == 0:
            domains[(r,c)] = set(range(1,10))
        else:
            domains[(r,c)] = {grid[r][c]}

def get_neighbors(r, c):
    neighbors = set()
    for i in range(9):
        neighbors.add((r,i))
        neighbors.add((i,c))

    br = 3 * (r // 3)
    bc = 3 * (c // 3)

    for i in range(br, br + 3):
        for j in range(bc, bc + 3):
            neighbors.add((i,j))

    neighbors.remove((r,c))
    return neighbors

arcs = []
for r in range(9):
    for c in range(9):
        for n in get_neighbors(r,c):
            arcs.append(((r,c), n))

def revise(X, Y):
    removed = False
    for x in set(domains[X]):
        found = False
        for y in domains[Y]:
            if x != y:
                found = True
                break

        if not found:
            domains[X].remove(x)
            removed = True
    return removed

def ac3():
    count_removed = 0
    while len(arcs) > 0:
        X, Y = arcs.pop(0)   # remove first element
        before = len(domains[X])
        if revise(X, Y):
            count_removed += before - len(domains[X])

            if len(domains[X]) == 0:
                return False, count_removed

            for Z in get_neighbors(X[0], X[1]):
                if Z != Y:
                    arcs.append((Z, X))

    return True, count_removed

result, removed = ac3()
print("AC-3 Success:", result)
print("Total values removed:", removed)

print("\nDomain Size Grid:")

for r in range(9):
    for c in range(9):
        print(len(domains[(r,c)]), end=" ")
    print()
