# 8-Puzzle using A* Search Algorithm

import heapq


# Heuristic 1: Misplaced Tiles
def misplaced(state, goal):

    count = 0

    for i in range(9):

        if state[i] != 0 and state[i] != goal[i]:
            count += 1

    return count


# Heuristic 2: Manhattan Distance
def manhattan(state, goal):

    distance = 0

    for i in range(9):

        tile = state[i]

        if tile != 0:

            j = goal.index(tile)

            current_row = i // 3
            current_col = i % 3

            goal_row = j // 3
            goal_col = j % 3

            distance += (
                abs(current_row - goal_row)
                + abs(current_col - goal_col)
            )

    return distance


# Generate neighboring states
def get_neighbors(state):

    neighbors = []

    zero = state.index(0)

    row = zero // 3
    col = zero % 3

    moves = [
        (-1, 0), (1, 0),
        (0, -1), (0, 1)
    ]

    for dr, dc in moves:

        nr = row + dr
        nc = col + dc

        if 0 <= nr < 3 and 0 <= nc < 3:

            new_index = nr * 3 + nc

            new_state = list(state)

            new_state[zero], new_state[new_index] = (
                new_state[new_index],
                new_state[zero]
            )

            neighbors.append(tuple(new_state))

    return neighbors


# A* Search Algorithm
def astar(start, goal, heuristic):

    pq = []

    g = 0
    h = heuristic(start, goal)
    f = g + h

    heapq.heappush(pq, (f, g, start, [start]))

    best_g = {start: 0}

    while pq:

        f, g, state, path = heapq.heappop(pq)

        if g > best_g[state]:
            continue

        if state == goal:
            return path

        for neighbor in get_neighbors(state):

            new_g = g + 1

            if new_g < best_g.get(
                neighbor, float("inf")
            ):

                best_g[neighbor] = new_g

                new_h = heuristic(neighbor, goal)
                new_f = new_g + new_h

                heapq.heappush(
                    pq,
                    (new_f, new_g, neighbor,
                     path + [neighbor])
                )

    return None


# Display puzzle
def display(state):

    for i in range(0, 9, 3):
        print(*state[i:i+3])

    print()


# Main program

goal = (1, 2, 3,
        8, 0, 4,
        7, 6, 5)

print("Enter 9 values of initial state:")
print("Use 0 for blank space")

start = tuple(map(int, input().split()))

if sorted(start) != list(range(9)):

    print("Invalid puzzle state")

else:

    print("\n1. Misplaced Tiles")
    print("2. Manhattan Distance")

    choice = input("Enter your choice: ")

    if choice == "1":
        heuristic = misplaced

    elif choice == "2":
        heuristic = manhattan

    else:
        print("Invalid choice")
        exit()

    print("\nInitial State:")
    display(start)

    print("Goal State:")
    display(goal)

    path = astar(start, goal, heuristic)

    if path is not None:

        print("Solution found!")
        print("Total moves:", len(path) - 1)

        for g, state in enumerate(path):

            h = heuristic(state, goal)

            print("Step:", g)
            print("g =", g, "h =", h, "f =", g+h)

            display(state)

    else:
        print("No solution found")