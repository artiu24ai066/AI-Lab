def forward_chaining(facts, rules, goal):
    known = set(facts)
    print("Initial Facts:", known)
    while True:
        new_fact = False
        for premises, conclusion in rules:
            if set(premises).issubset(known) and conclusion not in known:
                print("Applying Rule:", premises, "->", conclusion)
                known.add(conclusion)
                new_fact = True

                if conclusion == goal:
                    print("Goal Reached:", goal)
                    return True
        if not new_fact:
            break
    return goal in known


def backward_chaining(goal, facts, rules, visited=None):
    if visited is None:
        visited = set()

    print("Checking Goal:", goal)
    if goal in facts:
        print(goal, "is already a fact")
        return True

    if goal in visited:
        return False
    visited.add(goal)

    for premises, conclusion in rules:
        if conclusion == goal:
            print("Using Rule:", premises, "->", conclusion)
            all_true = True
            for p in premises:
                if not backward_chaining(p, facts, rules, visited):
                    all_true = False
                    break
            if all_true:
                return True
    return False


def resolve(clause1, clause2):
    result = []
    for literal in clause1:
        if literal.startswith("~"):
            opposite = literal[1:]
        else:
            opposite = "~" + literal

        if opposite in clause2:
            new_clause = set(clause1 + clause2)
            new_clause.remove(literal)
            new_clause.remove(opposite)
            result.append(list(new_clause))
    return result


def resolution(kb, goal):
    clauses = kb[:]
    clauses.append(["~" + goal])

    print("Initial Clauses:", clauses)
    while True:
        new = []
        for i in range(len(clauses)):
            for j in range(i + 1, len(clauses)):
                resolvents = resolve(clauses[i], clauses[j])

                for r in resolvents:
                    print("Resolving", clauses[i], "and", clauses[j], "=>", r)
                    if r == []:
                        print("Empty Clause Found")
                        return True
                    if r not in clauses and r not in new:
                        new.append(r)
        if not new:
            return False
        clauses.extend(new)


# Forward Chaining
print("\nForward Chaining (a)")
facts = ["A", "B", "M"]
rules = [
    (["P"], "Q"),
    (["L", "M"], "P"),
    (["A", "B"], "L")
]
print(forward_chaining(facts, rules, "Q"))


print("\nForward Chaining (b)")
facts = ["A", "E"]
rules = [
    (["A"], "B"),
    (["B"], "C"),
    (["C"], "D"),
    (["D", "E"], "F")
]
print(forward_chaining(facts, rules, "F"))


# Backward Chaining
print("\nBackward Chaining (a)")
facts = {"A", "B"}
rules = [
    (["P"], "Q"),
    (["R"], "Q"),
    (["A"], "P"),
    (["B"], "R")
]
print(backward_chaining("Q", facts, rules))


print("\nBackward Chaining (b)")
facts = {"A", "E"}
rules = [
    (["A"], "B"),
    (["B", "C"], "D"),
    (["E"], "C")
]
print(backward_chaining("D", facts, rules))


# Resolution
print("\nResolution (a)")
kb = [
    ["P", "Q"],      # P v Q
    ["~P", "R"],     # P -> R
    ["~Q", "S"],     # Q -> S
    ["~R", "S"]      # R -> S
]
print(resolution(kb, "S"))


print("\nResolution (b)")
kb = [
    ["~P", "Q"],     # P -> Q
    ["~Q", "R"],     # Q -> R
    ["~S", "~R"],    # S -> ~R
    ["P"]
]
print(resolution(kb, "S"))
