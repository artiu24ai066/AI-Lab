variables = ['P1', 'P2', 'P3', 'P4', 'P5', 'P6']
domains = {
    'P1': {'R1'},
    'P2': {'R1', 'R2', 'R3'},
    'P3': {'R1', 'R2', 'R3'},
    'P4': {'R1', 'R2', 'R3'},
    'P5': {'R1', 'R2', 'R3'},
    'P6': {'R1', 'R2', 'R3'}
}

neighbors = {
    'P1': ['P2', 'P3', 'P6'],
    'P2': ['P1', 'P3', 'P4'],
    'P3': ['P1', 'P2', 'P5'],
    'P4': ['P2', 'P6'],
    'P5': ['P3', 'P6'],
    'P6': ['P1', 'P4', 'P5']
}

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
    queue = []
    for Xi in variables:
        for Xj in neighbors[Xi]:
            queue.append((Xi, Xj))

    while queue:
        Xi, Xj = queue.pop(0)
        if revise(Xi, Xj):
            if len(domains[Xi]) == 0:
                return False

            for Xk in neighbors[Xi]:
                if Xk != Xj:
                    queue.append((Xk, Xi))
    return True

print("AC-3 Result:", ac3())
print("Domains:", domains)
