from itertools import permutations

cities = ['A', 'B', 'C', 'D']

distance = {
    ('A', 'B'): 10, ('A', 'C'): 15, ('A', 'D'): 20,
    ('B', 'C'): 35, ('B', 'D'): 25,
    ('C', 'D'): 30
}

def get_distance(a, b):
    return distance.get((a, b), distance.get((b, a), 0))

start = 'A'
min_cost = float('inf')
best_route = None

for route in permutations([c for c in cities if c != start]):
    path = [start] + list(route) + [start]
    cost = 0

    for i in range(len(path) - 1):
        cost += get_distance(path[i], path[i + 1])

    if cost < min_cost:
        min_cost = cost
        best_route = path

print("Shortest Route:", " -> ".join(best_route))
print("Minimum Distance:", min_cost)
