import random

cities = ['A','B','C','D','E','F','G','H']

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

def cost(tour):
    c = 0
    for i in range(len(tour)-1):
        c += dist[tour[i]][tour[i+1]]
    c += dist[tour[-1]][tour[0]]
    return c


def fitness(tour):
    return 1 / cost(tour)


def create_population(n):
    pop = []
    for _ in range(n):
        t = list(range(8))
        random.shuffle(t)
        pop.append(t)
    return pop


def select(pop):
    pop = sorted(pop, key=cost)
    return pop[:2]


def one_point_crossover(p1,p2):

    point = random.randint(1,6)

    child = p1[:point]

    for city in p2:
        if city not in child:
            child.append(city)

    return child


def two_point_crossover(p1,p2):

    a,b = sorted(random.sample(range(8),2))

    child = [None]*8
    child[a:b] = p1[a:b]

    ptr = 0

    for city in p2:
        if city not in child:
            while child[ptr] != None:
                ptr += 1
            child[ptr] = city

    return child


def mutate(tour):

    i,j = random.sample(range(8),2)
    tour[i],tour[j] = tour[j],tour[i]


def genetic_algorithm(generations=200, pop_size=10, crossover_mode='both'):

    population = create_population(pop_size)

    for _ in range(generations):

        p1,p2 = select(population)

        # produce children according to selected crossover mode
        child1 = None
        child2 = None
        if crossover_mode == 'one':
            child1 = one_point_crossover(p1,p2)
            child2 = one_point_crossover(p1,p2)
        elif crossover_mode == 'two':
            child1 = two_point_crossover(p1,p2)
            child2 = two_point_crossover(p1,p2)
        else:
            child1 = one_point_crossover(p1,p2)
            child2 = two_point_crossover(p1,p2)

        if child1 is not None:
            mutate(child1)
            population.append(child1)
        if child2 is not None:
            mutate(child2)
            population.append(child2)

        population = sorted(population,key=cost)[:pop_size]

    best = min(population,key=cost)

    return best, cost(best)


if __name__ == '__main__':
    # run and show result for one-point crossover
    best1, c1 = genetic_algorithm(crossover_mode='one')
    print("One-Point Crossover -> Best Path:", best1)
    print("One-Point Crossover -> Cost:", c1)
    print()

    # run and show result for two-point crossover
    best2, c2 = genetic_algorithm(crossover_mode='two')
    print("Two-Point Crossover -> Best Path:", best2)
    print("Two-Point Crossover -> Cost:", c2)