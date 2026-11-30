import random

def heuristic(state):
    conflicts = 0
    for i in range(4):
        for j in range(i + 1, 4):
            if state[i] == state[j] or abs(state[i] - state[j]) == abs(i - j):
                conflicts += 1
    return conflicts

def hill_climbing():
    state = [random.randint(0, 3) for _ in range(4)]

    while True:
        h = heuristic(state)
        if h == 0:
            return state

        best = state
        best_h = h

        for col in range(4):
            for row in range(4):
                neighbor = state.copy()
                neighbor[col] = row
                nh = heuristic(neighbor)

                if nh < best_h:
                    best = neighbor
                    best_h = nh

        if best == state:
            return None

        state = best

solution = hill_climbing()

if solution:
    print("Solution:", solution)
    for row in range(4):
        print(" ".join("Q" if solution[col] == row else "." for col in range(4)))
else:
    print("Local optimum reached. Restart and try again.")






