import random

n = 8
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

def cost(path):
    c = 0
    for i in range(n-1):
        c += dist[path[i]][path[i+1]]
    c += dist[path[-1]][path[0]]
    return c

def create_population(size):
    return [random.sample(range(n), n) for _ in range(size)]

def selection(pop):
    pop.sort(key=cost)
    return pop[:4]

# One-point crossover
def one_point(p1, p2):
    point = random.randint(1, n-2)
    child = p1[:point]

    for city in p2:
        if city not in child:
            child.append(city)
    return child

# Two-point crossover
def two_point(p1, p2):
    a, b = sorted(random.sample(range(n), 2))
    child = [-1]*n
    child[a:b] = p1[a:b]
    pos = b

    for city in p2:
        if city not in child:
            if pos == n:
                pos = 0
            child[pos] = city
            pos += 1
    return child

def mutate(path):
    i, j = random.sample(range(n), 2)
    path[i], path[j] = path[j], path[i]
    return path

pop = create_population(10)

for _ in range(100):
    parents = selection(pop)
    new_pop = parents[:]

    while len(new_pop) < 10:
        p1, p2 = random.sample(parents, 2)

        # choose crossover type
        if random.random() < 0.5:
            child = one_point(p1, p2)
        else:
            child = two_point(p1, p2)
        if random.random() < 0.1:
            child = mutate(child)
        new_pop.append(child)
    pop = new_pop

best = min(pop, key=cost)

print("Best Path:", best)
print("Cost:", cost(best))
