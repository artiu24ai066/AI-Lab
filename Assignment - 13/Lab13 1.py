def NOT(p):
    return not p

def AND(p, q):
    return p and q

def OR(p, q):
    return p or q

def IMPLIES(p, q):
    return (not p) or q

def BICONDITIONAL(p, q):
    return p == q


# 1. ~P -> Q
print("\n1. ~P -> Q")
print("P Q Result")
for p in [False, True]:
    for q in [False, True]:
        r = IMPLIES(NOT(p), q)
        print(p, q, r)


# 2. ~P AND ~Q
print("\n2. ~P AND ~Q")
print("P Q Result")
for p in [False, True]:
    for q in [False, True]:
        r = AND(NOT(p), NOT(q))
        print(p, q, r)


# 3. ~P OR ~Q
print("\n3. ~P OR ~Q")
print("P Q Result")
for p in [False, True]:
    for q in [False, True]:
        r = OR(NOT(p), NOT(q))
        print(p, q, r)


# 4. ~P -> ~Q
print("\n4. ~P -> ~Q")
print("P Q Result")
for p in [False, True]:
    for q in [False, True]:
        r = IMPLIES(NOT(p), NOT(q))
        print(p, q, r)


# 5. ~P <-> ~Q
print("\n5. ~P <-> ~Q")
print("P Q Result")
for p in [False, True]:
    for q in [False, True]:
        r = BICONDITIONAL(NOT(p), NOT(q))
        print(p, q, r)


# 6. (P OR Q) AND (~P -> Q)
print("\n6. (P OR Q) AND (~P -> Q)")
print("P Q Result")
for p in [False, True]:
    for q in [False, True]:
        r = AND(OR(p, q), IMPLIES(NOT(p), q))
        print(p, q, r)


# 7. (P OR Q) -> ~R
print("\n7. (P OR Q) -> ~R")
print("P Q R Result")
for p in [False, True]:
    for q in [False, True]:
        for x in [False, True]:
            r = IMPLIES(OR(p, q), NOT(x))
            print(p, q, x, r)


# 8. ((P OR Q)->~R) <-> ((~P AND ~Q)->~R)
print("\n8. ((P OR Q)->~R) <-> ((~P AND ~Q)->~R)")
print("P Q R Result")
for p in [False, True]:
    for q in [False, True]:
        for x in [False, True]:
            a = IMPLIES(OR(p, q), NOT(x))
            b = IMPLIES(AND(NOT(p), NOT(q)), NOT(x))
            r = BICONDITIONAL(a, b)
            print(p, q, x, r)


# 9. ((P->Q) AND (Q->R)) -> (Q->R)
print("\n9. ((P->Q) AND (Q->R)) -> (Q->R)")
print("P Q R Result")
for p in [False, True]:
    for q in [False, True]:
        for x in [False, True]:
            a = IMPLIES(p, q)
            b = IMPLIES(q, x)
            r = IMPLIES(AND(a, b), b)
            print(p, q, x, r)


# 10. ((P->(Q OR R)) -> (~P AND ~Q AND ~R))
print("\n10. ((P->(Q OR R)) -> (~P AND ~Q AND ~R))")
print("P Q R Result")
for p in [False, True]:
    for q in [False, True]:
        for x in [False, True]:
            a = IMPLIES(p, OR(q, x))
            b = AND(NOT(p), AND(NOT(q), NOT(x)))
            r = IMPLIES(a, b)
            print(p, q, x, r)
