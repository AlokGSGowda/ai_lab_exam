# Propositional Logic - Truth Table Entailment

from itertools import product


# Implication function
def implies(p, q):
    return not p or q


# Knowledge Base
def KB(model):

    P = model["P"]
    Q = model["Q"]
    R = model["R"]

    return (
        implies(Q, P)
        and implies(P, not Q)
        and (Q or R)
    )


# Query 1: R
def query1(model):
    return model["R"]


# Query 2: R -> P
def query2(model):
    return implies(model["R"], model["P"])


# Query 3: Q -> R
def query3(model):
    return implies(model["Q"], model["R"])


# Truth Table Enumeration Algorithm
def tt_entails(KB, query):

    symbols = ["P", "Q", "R"]

    return tt_check_all(KB, query, symbols, {})


# Recursively check all models
def tt_check_all(KB, query, symbols, model):

    if not symbols:

        if KB(model):
            return query(model)

        else:
            return True

    else:

        P = symbols[0]
        rest = symbols[1:]

        return (
            tt_check_all(
                KB, query, rest,
                {**model, P: True}
            )

            and

            tt_check_all(
                KB, query, rest,
                {**model, P: False}
            )
        )


# Convert True/False to T/F
def tf(value):
    return "T" if value else "F"


# Display truth table
print("TRUTH TABLE")
print("-" * 42)

print("P Q R | Q->P | P->~Q | Q OR R | KB")

print("-" * 42)

for P, Q, R in product([False, True], repeat=3):

    model = {"P": P, "Q": Q, "R": R}

    s1 = implies(Q, P)
    s2 = implies(P, not Q)
    s3 = Q or R

    print(
        tf(P), tf(Q), tf(R),
        "|  ", tf(s1),
        " |   ", tf(s2),
        " |   ", tf(s3),
        "  |", tf(KB(model))
    )


# Display entailment results
print("\nEntailment Results:")

print("KB entails R:",
      tt_entails(KB, query1))

print("KB entails R -> P:",
      tt_entails(KB, query2))

print("KB entails Q -> R:",
      tt_entails(KB, query3))