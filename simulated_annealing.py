# Simulated Annealing for 8-Queens

import random
import math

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

# Generate random neighboring state
def random_neighbor(state):

    new_state = state.copy()
    n = len(state)

    col = random.randrange(n)
    row = random.randrange(n)

    while row == state[col]:
        row = random.randrange(n)

    new_state[col] = row

    return new_state

# Simulated Annealing algorithm
def simulated_annealing(current):

    T = 100
    cooling_factor = 0.999
    min_temperature = 0.001

    best = current.copy()

    while T > min_temperature:

        current_cost = conflicts(current)

        if current_cost == 0:
            return current

        next_state = random_neighbor(current)

        next_cost = conflicts(next_state)

        delta_E = current_cost - next_cost

        if delta_E > 0:

            current = next_state

        else:

            p = math.exp(delta_E / T)

            if random.random() < p:
                current = next_state

        # Remember the best arrangement found
        if conflicts(current) < conflicts(best):
            best = current.copy()

        # Reduce temperature
        T = T * cooling_factor

    return best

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
n = 8

initial = [
    random.randrange(n)
    for _ in range(n)
]

print("Initial State:", initial)

print("\nInitial Board:")
display(initial)

print("\nInitial Conflicts:",
      conflicts(initial))

print("\nApplying Simulated Annealing...")

solution = simulated_annealing(initial)

if conflicts(solution) == 0:
    print("\nSolution Found!")
else:
    print("\nOptimal solution not found")
    print("Best arrangement found:")

print("\nFinal State:", solution)

print("\nFinal Board:")
display(solution)

print("\nFinal Conflicts:",
      conflicts(solution))