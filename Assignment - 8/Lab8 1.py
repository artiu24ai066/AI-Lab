import random

dist = [
[0,10,15,20,25,30,35,40],
[12,0,35,15,20,25,30,45],
[25,30,0,10,40,20,15,35],
[18,25,12,0,15,30,20,10],
[22,18,28,20,0,15,25,30],
[35,22,18,28,12,0,40,20],
[30,35,22,18,28,32,0,15],
[40,28,35,22,18,25,12,0]
]

n = 8
def cost(path):
    c = 0
    for i in range(n-1):
        c += dist[path[i]][path[i+1]]
    c += dist[path[-1]][path[0]]
    return c

def local_beam_search(k=10, iterations=100):
    states = [random.sample(range(n), n) for _ in range(k)]
    for _ in range(iterations):
        neighbors = []
        for s in states:
            for i in range(n):
                for j in range(i+1,n):
                    new = s[:]
                    new[i],new[j] = new[j],new[i]
                    neighbors.append(new)

        neighbors.sort(key=cost)
        states = neighbors[:k]

    best = min(states,key=cost)
    return best,cost(best)

path,c = local_beam_search(10, 100)

print("Best Path:",path)
print("Cost:",c)
