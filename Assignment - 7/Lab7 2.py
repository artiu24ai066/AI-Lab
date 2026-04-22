import random, math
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
    steps = 0
    while steps < limit:
        cur = h(s)
        if cur == 0: return s, steps, "SOLVED"
        best = cur
        best_states = []
        for col in range(N):
            old = s[col]
            for row in range(N):
                if row == old: 
                    continue
                t = s[:]; t[col] = row
                ht = h(t)
                if ht < best:
                    best = ht; best_states = [t]
                elif ht == best and ht < cur:
                    best_states.append(t)
        if best >= cur or not best_states:
            return s, steps, "FAIL_LOCAL_MIN"
        s = random.choice(best_states)
        steps += 1
    return s, steps, "FAIL_LIMIT"

def first_choice(s, limit=20000):
    steps = 0
    while steps < limit:
        cur = h(s)
        if cur == 0: return s, steps, "SOLVED"

        # shuffled moves until find better
        moves = []
        for col in range(N):
            for row in range(N):
                if row != s[col]:
                    moves.append((col, row))
        random.shuffle(moves)

        improved = False
        for col, row in moves:
            t = s[:]; t[col] = row
            if h(t) < cur:
                s = t
                improved = True
                break

        if not improved:
            return s, steps, "FAIL_LOCAL_MIN"

        steps += 1

    return s, steps, "FAIL_LIMIT"

def random_restart(trials=50, restarts=50):
    # restart steepest-ascent
    results = []
    for _ in range(trials):
        total_steps = 0
        init_h = h(rand_board())
        final_h = None
        status = "FAIL"

        for _ in range(restarts):
            s = rand_board()
            s, steps, st = steepest(s)
            total_steps += steps
            final_h = h(s)
            status = st
            if st == "SOLVED":
                break

        results.append((init_h, final_h, total_steps, "SOLVED" if final_h == 0 else status))
    return results

def annealing(s, limit=200000, T=30.0, alpha=0.995):
    init = h(s)
    steps = 0
    while steps < limit:
        cur = h(s)
        if cur == 0:
            return init, 0, steps, "SOLVED"

        # random neighbor (move one queen)
        col = random.randrange(N)
        row = random.randrange(N)
        while row == s[col]:
            row = random.randrange(N)
        t = s[:]
        t[col] = row

        nxt = h(t)
        d = nxt - cur

        if d <= 0:
            s = t
        else:
            if T > 1e-12 and random.random() < math.exp(-d / T):
                s = t

        T *= alpha
        steps += 1

    return init, h(s), steps, ("SOLVED" if h(s) == 0 else "FAIL_LIMIT")

def run50_first_choice():
    out = []
    for _ in range(50):
        b = rand_board()
        init = h(b)
        final_board, steps, status = first_choice(b)
        out.append((init, h(final_board), steps, status))
    return out

def run50_anneal():
    out = []
    for _ in range(50):
        out.append(annealing(rand_board()))
    return out

def summary(name, data):
    solved = sum(1 for x in data if x[3] == "SOLVED")
    local  = sum(1 for x in data if "LOCAL_MIN" in x[3])
    avg_steps = sum(x[2] for x in data) / len(data)
    print(f"\n{name}")
    print("Solved:", solved, "/50 | LocalMin:", local, "| Avg steps:", round(avg_steps,2))
    print("Sample (init_h, final_h, steps, status):", data[:5])

if __name__ == "__main__":
    random.seed(1)

    fc = run50_first_choice()
    rr = random_restart(trials=50, restarts=50)
    sa = run50_anneal()

    summary("First-choice Hill Climbing", fc)
    summary("Random-restart Hill Climbing", rr)
    summary("Simulated Annealing", sa)
