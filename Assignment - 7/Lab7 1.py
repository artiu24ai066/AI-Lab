import random
N = 8
def h(s):
    a = 0
    for c1 in range(N):
        for c2 in range(c1+1, N):
            r1, r2 = s[c1], s[c2]
            if r1 == r2 or abs(r1-r2) == abs(c1-c2):
                a += 1
    return a

def rand_board():
    return [random.randrange(N) for _ in range(N)]

def steepest(s, limit=2000):
    init = h(s); steps = 0    # h(s) how many pairs of queens are attacking each other
    while steps < limit:
        cur = h(s)
        if cur == 0:
            return init, 0, steps, "SOLVED"

        best = cur
        best_states = []

        # checking all neighbors: move one queen within its column
        for col in range(N):
            old = s[col]
            for row in range(N):
                if row == old: 
                    continue
                t = s[:]
                t[col] = row
                ht = h(t)
                if ht < best:
                    best = ht
                    best_states = [t]
                elif ht == best and ht < cur:
                    best_states.append(t)

        # if no better neighbor => local minimum / plateau
        if best >= cur or not best_states:
            return init, cur, steps, "FAIL_LOCAL_MIN"

        s = random.choice(best_states)
        steps += 1

    return init, h(s), steps, "FAIL_LIMIT"

if __name__ == "__main__":
    random.seed(1)

    results = []
    for _ in range(50):
        board = rand_board()
        results.append(steepest(board))

    print("Run | init_h | final_h | steps | status")
    for i, (ih, fh, st, status) in enumerate(results, 1):
        print(f"{i:>3} | {ih:>6} | {fh:>7} | {st:>5} | {status}")

    # Simple proof of local minimum:
    # If status = FAIL_LOCAL_MIN then final_h>0 and no neighbor had lower h (algorithm stopped).
    fails = sum(1 for r in results if r[3] == "FAIL_LOCAL_MIN")
    solved = sum(1 for r in results if r[3] == "SOLVED")
    print("\nSolved:", solved, "/50")
    print("Stopped at local minima/plateaus:", fails)
