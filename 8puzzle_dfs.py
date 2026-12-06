# 8-Puzzle using Depth First Search

# Generate neighboring states
def get_neighbors(state):

    neighbors = []

    zero = state.index(0)
    row = zero // 3
    col = zero % 3

    # DOWN, RIGHT, UP, LEFT
    moves = [(1, 0), (0, 1),
             (-1, 0), (0, -1)]

    for dr, dc in moves:

        nr = row + dr
        nc = col + dc

        if 0 <= nr < 3 and 0 <= nc < 3:

            new_index = nr * 3 + nc

            new_state = list(state)

            new_state[zero], new_state[new_index] = (
                new_state[new_index], new_state[zero]
            )

            neighbors.append(tuple(new_state))

    return neighbors


# Check solvability
def is_solvable(state):

    tiles = [x for x in state if x != 0]
    inversions = 0

    for i in range(len(tiles)):
        for j in range(i + 1, len(tiles)):

            if tiles[i] > tiles[j]:
                inversions += 1

    return inversions % 2 == 0


# DFS algorithm
def dfs(start, goal):

    stack = [(start, None)]
    visited = set()
    parent = {}

    while stack:

        state, previous = stack.pop()

        if state in visited:
            continue

        visited.add(state)
        parent[state] = previous

        if state == goal:

            path = []

            while state is not None:
                path.append(state)
                state = parent[state]

            return path[::-1]

        for neighbor in reversed(get_neighbors(state)):

            if neighbor not in visited:
                stack.append((neighbor, state))

    return None


# Display puzzle
def display(state):

    for i in range(0, 9, 3):
        print(*state[i:i+3])

    print()


# Main program
start = (1, 2, 3,
         4, 0, 6,
         7, 5, 8)

goal = (1, 2, 3,
        4, 5, 6,
        7, 8, 0)

print("Initial State:")
display(start)

print("Goal State:")
display(goal)

if not is_solvable(start):

    print("No solution found")

else:

    path = dfs(start, goal)

    if path is not None:

        print("Solution found!")
        print("Moves:", len(path) - 1)

        for state in path:
            display(state)

    else:
        print("No solution found")