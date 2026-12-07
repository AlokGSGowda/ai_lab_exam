# Alpha-Beta Pruning Algorithm

# Function to collect pruned leaf values
def get_leaves(node):

    if isinstance(node, int):
        return [node]

    leaves = []

    for child in node:
        leaves.extend(get_leaves(child))

    return leaves


# Alpha-Beta Pruning
def alpha_beta(node, alpha, beta, isMax):

    # Terminal node
    if isinstance(node, int):
        print("Evaluating leaf:", node)
        return node

    # MAX player
    if isMax:

        best = float("-inf")

        for i, child in enumerate(node):

            value = alpha_beta(
                child, alpha, beta, False
            )

            best = max(best, value)

            alpha = max(alpha, best)

            print("MAX:",
                  "Best =", best,
                  "Alpha =", alpha,
                  "Beta =", beta)

            if alpha >= beta:

                for remaining in node[i+1:]:

                    print("Pruned:",
                          get_leaves(remaining))

                break

        return best

    # MIN player
    else:

        best = float("inf")

        for i, child in enumerate(node):

            value = alpha_beta(
                child, alpha, beta, True
            )

            best = min(best, value)

            beta = min(beta, best)

            print("MIN:",
                  "Best =", best,
                  "Alpha =", alpha,
                  "Beta =", beta)

            if alpha >= beta:

                for remaining in node[i+1:]:

                    print("Pruned:",
                          get_leaves(remaining))

                break

        return best


# Main program

tree = [
    [[10, 9], [14, 18]],
    [[5, 4], [50, 3]]
]

alpha = float("-inf")
beta = float("inf")

result = alpha_beta(tree, alpha, beta, True)

print("\nOptimal value of MAX node:", result)