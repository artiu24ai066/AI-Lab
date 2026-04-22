maze = [
    [2, 0, 0, 0, 1],
    [0, 1, 0, 0, 3],
    [0, 3, 0, 1, 1],
    [0, 1, 0, 0, 1],
    [3, 0, 0, 0, 3],
]
N = 5
DIRS = [(-1,0,'U'), (1,0,'D'), (0,-1,'L'), (0,1,'R')]

class MinHeap:
    def __init__(self):
        self.a = [] 

    def empty(self):
        return len(self.a) == 0

    def push(self, item):
        self.a.append(item)
        i = len(self.a) - 1
        while i > 0:
            p = (i - 1) // 2
            if self.a[p] <= self.a[i]:
                break
            self.a[p], self.a[i] = self.a[i], self.a[p]
            i = p

    def pop(self):
        top = self.a[0]
        last = self.a.pop()
        if self.a:
            self.a[0] = last
            self._sift_down(0)
        return top

    def _sift_down(self, i):
        n = len(self.a)
        while True:
            l = 2*i + 1
            r = 2*i + 2
            smallest = i

            if l < n and self.a[l] < self.a[smallest]:
                smallest = l
            if r < n and self.a[r] < self.a[smallest]:
                smallest = r

            if smallest == i:
                break

            self.a[i], self.a[smallest] = self.a[smallest], self.a[i]
            i = smallest

def is_boundary(r, c):
    return r == 0 or c == 0 or r == N-1 or c == N-1

def manhattan(r1, c1, r2, c2):
    return abs(r1 - r2) + abs(c1 - c2)

# find start + rewards
start = None
rewards = []
for r in range(N):
    for c in range(N):
        if maze[r][c] == 2:
            start = (r, c)
        elif maze[r][c] == 3:
            rewards.append((r, c))

rid = {pos: i for i, pos in enumerate(rewards)}
ALL = (1 << len(rewards)) - 1

def h(r, c, mask):
    # nearest remaining reward
    rem = []
    for p in rewards:
        if (mask & (1 << rid[p])) == 0:
            rem.append(p)

    if rem:
        best = 10**9
        for (rr, cc) in rem:
            d = manhattan(r, c, rr, cc)
            if d < best:
                best = d
        return best

    # all collected -> go to boundary to "exit"
    return min(r, c, N-1-r, N-1-c)

def astar_collect_all_rewards():
    sr, sc = start
    start_state = (sr, sc, 0)

    pq = MinHeap()
    pq.push((h(sr, sc, 0), 0, start_state))  

    best_g = {start_state: 0}
    parent = {}  # state -> (prev_state, action)

    while not pq.empty():
        f, g, state = pq.pop()
        r, c, mask = state

        # skip outdated entry
        if g != best_g.get(state, 10**9):
            continue

        # goal: all rewards collected AND at boundary => can exit
        if mask == ALL and is_boundary(r, c):
            path = [(r, c)]
            actions = []
            cur = state
            while cur in parent:
                prev, act = parent[cur]
                actions.append(act)
                path.append((prev[0], prev[1]))
                cur = prev
            path.reverse()
            actions.reverse()
            return path, actions

        for dr, dc, act in DIRS:
            nr, nc = r + dr, c + dc
            if not (0 <= nr < N and 0 <= nc < N):
                continue
            if maze[nr][nc] == 1:
                continue

            nmask = mask
            if (nr, nc) in rid:
                nmask |= (1 << rid[(nr, nc)])

            nstate = (nr, nc, nmask)
            ng = g + 1

            if ng < best_g.get(nstate, 10**9):
                best_g[nstate] = ng
                parent[nstate] = (state, act)
                nf = ng + h(nr, nc, nmask)
                pq.push((nf, ng, nstate))

    return None, None

path, actions = astar_collect_all_rewards()
print("Path:", path)
print("Actions:", "".join(actions) if actions else None)
print("Steps:", len(actions) if actions else None)
