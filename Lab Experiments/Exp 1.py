from heapq import heappush, heappop

def heuristic(state, goal):
    distance = 0
    for i in range(9):
        if state[i] != 0:
            goal_pos = goal.index(state[i])
            distance += abs(i // 3 - goal_pos // 3)
            distance += abs(i % 3 - goal_pos % 3)
    return distance

def get_neighbors(state):
    neighbors = []
    pos = state.index(0)
    moves = [-3, 3, -1, 1]

    for move in moves:
        new_pos = pos + move

        if 0 <= new_pos < 9:
            if move == -1 and pos % 3 == 0:
                continue
            if move == 1 and pos % 3 == 2:
                continue

            new_state = list(state)
            new_state[pos], new_state[new_pos] = new_state[new_pos], new_state[pos]
            neighbors.append(tuple(new_state))

    return neighbors

def solve(start, goal):
    pq = []
    heappush(pq, (0, start))

    visited = set()
    parent = {start: None}
    cost = {start: 0}

    while pq:
        _, current = heappop(pq)

        if current == goal:
            path = []
            while current:
                path.append(current)
                current = parent[current]
            return path[::-1]

        if current in visited:
            continue

        visited.add(current)

        for neighbor in get_neighbors(current):
            new_cost = cost[current] + 1

            if neighbor not in cost or new_cost < cost[neighbor]:
                cost[neighbor] = new_cost
                priority = new_cost + heuristic(neighbor, goal)
                heappush(pq, (priority, neighbor))
                parent[neighbor] = current

    return None

start = (1, 2, 3,
         4, 0, 6,
         7, 5, 8)

goal = (1, 2, 3,
        4, 5, 6,
        7, 8, 0)

path = solve(start, goal)

if path:
    print("Solution Found:")
    for state in path:
        for i in range(0, 9, 3):
            print(state[i:i+3])
        print()
    print("Total Moves:", len(path) - 1)
else:
    print("No Solution Found")
