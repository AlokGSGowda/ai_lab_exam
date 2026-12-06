# Hill Climbing Algorithm for N-Queens

import random


# Generate random state
def random_state(n):

    return [random.randrange(n) for _ in range(n)]


# Calculate number of attacking pairs
def conflicts(state):

    count = 0
    n = len(state)

    for i in range(n):
        for j in range(i + 1, n):

            if (state[i] == state[j] or
                abs(state[i] - state[j]) == abs(i - j)):

                count += 1

    return count


# Generate neighboring states
def get_neighbors(state):

    neighbors = []
    n = len(state)

    for col in range(n):

        for row in range(n):

            if row != state[col]:

                new_state = state.copy()
                new_state[col] = row

                neighbors.append(new_state)

    return neighbors


# Hill Climbing Algorithm
def hill_climbing(current, max_restarts=1000):

    n = len(current)
    restarts = 0

    while True:

        current_cost = conflicts(current)

        if current_cost == 0:
            return current

        neighbors = get_neighbors(current)

        best = min(neighbors, key=conflicts)

        best_cost = conflicts(best)

        if best_cost < current_cost:

            current = best

        else:

            if restarts >= max_restarts:
                return None

            current = random_state(n)
            restarts += 1


# Display chessboard
def display(state):

    n = len(state)

    for row in range(n):

        for col in range(n):

            if state[col] == row:
                print("Q", end=" ")
            else:
                print(".", end=" ")

        print()


# Main program
n = int(input("Enter number of queens: "))

if n < 1:

    print("Invalid input")

elif n == 2 or n == 3:

    print("No solution exists")

else:

    initial = random_state(n)

    print("\nInitial Board:")
    display(initial)

    print("Initial State:", initial)

    print("Number of attacking pairs:",
          conflicts(initial))

    print("\nApplying Hill Climbing...")

    solution = hill_climbing(initial)

    if solution is not None:

        print("\nSolution Found!")

        print("\nFinal Board:")
        display(solution)

        print("Final State:", solution)

        print("Number of attacking pairs:",
              conflicts(solution))

    else:

        print("Solution not found within restart limit")
