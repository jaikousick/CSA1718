from collections import deque

def solve():
    start = (3, 3, 1)
    goal = (0, 0, 0)

    moves = [(1, 0), (2, 0), (0, 1),
             (0, 2), (1, 1)]

    queue = deque([(start, [])])
    visited = set()

    while queue:
        state, path = queue.popleft()

        if state in visited:
            continue

        visited.add(state)
        path = path + [state]

        if state == goal:
            for step in path:
                print(step)
            print("Solution Found!")
            return

        m, c, boat = state

        for x, y in moves:
            if boat == 1:
                new_state = (m-x, c-y, 0)
            else:
                new_state = (m+x, c+y, 1)

            nm, nc, nb = new_state

            if (0 <= nm <= 3 and 0 <= nc <= 3 and
                (nm == 0 or nm >= nc) and
                (3-nm == 0 or (3-nm) >= (3-nc))):
                if new_state not in visited:
                    queue.append((new_state, path))

solve()
