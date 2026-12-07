# First Order Logic - Resolution

from collections import deque


# Literal representation:
# (positive_sign, predicate, arguments)

def pos(name, *args):
    return (True, name, args)


def neg(name, *args):
    return (False, name, args)


# Knowledge base in CNF
KB = [

    # C1
    [neg("Food", "?x"),
     pos("Likes", "John", "?x")],

    # C2
    [pos("Food", "Apple")],

    # C3
    [pos("Food", "Vegetables")],

    # C4
    [neg("Eats", "?y", "?z"),
     pos("Killed", "?y"),
     pos("Food", "?z")],

    # C5
    [pos("Eats", "Anil", "Peanuts")],

    # C6
    [pos("Alive", "Anil")],

    # C7
    [neg("Eats", "Anil", "?w"),
     pos("Eats", "Harry", "?w")],

    # C8
    [pos("Killed", "?g"),
     pos("Alive", "?g")],

    # C9
    [neg("Alive", "?k"),
     neg("Killed", "?k")]
]


# Check variable
def is_variable(term):
    return term.startswith("?")


# Apply substitution to a term
def substitute(term, subst):

    while term in subst:
        term = subst[term]

    return term


# Unify two atoms
def unify(a, b):

    if a[1] != b[1]:
        return None

    if len(a[2]) != len(b[2]):
        return None

    subst = {}

    for x, y in zip(a[2], b[2]):

        x = substitute(x, subst)
        y = substitute(y, subst)

        if x == y:
            continue

        if is_variable(x):
            subst[x] = y

        elif is_variable(y):
            subst[y] = x

        else:
            return None

    return subst


# Apply substitution to literal
def apply_substitution(literal, subst):

    sign, name, args = literal

    return (
        sign,
        name,
        tuple(substitute(a, subst) for a in args)
    )


# Rename variables to avoid conflicts
def standardize(clause, suffix):

    return [
        (
            sign,
            name,
            tuple(
                a + suffix if is_variable(a) else a
                for a in args
            )
        )
        for sign, name, args in clause
    ]


# Resolve two clauses
def resolve(c1, c2):

    resolvents = []

    for i, l1 in enumerate(c1):

        for j, l2 in enumerate(c2):

            # Opposite signs required
            if l1[0] == l2[0]:
                continue

            subst = unify(l1, l2)

            if subst is not None:

                remaining = (
                    c1[:i] + c1[i+1:]
                    + c2[:j] + c2[j+1:]
                )

                result = [
                    apply_substitution(lit, subst)
                    for lit in remaining
                ]

                # Remove duplicate literals
                result = list(dict.fromkeys(result))

                resolvents.append(result)

    return resolvents


# Display a clause
def display(clause):

    if not clause:
        return "{} Empty clause"

    parts = []

    for sign, name, args in clause:

        text = name + "(" + ", ".join(args) + ")"

        if not sign:
            text = "NOT " + text

        parts.append(text)

    return " OR ".join(parts)


# Normalize variable names for duplicate checking
def clause_key(clause):

    mapping = {}
    result = []

    for sign, name, args in sorted(clause):

        new_args = []

        for arg in args:

            if is_variable(arg):

                if arg not in mapping:
                    mapping[arg] = "?" + str(len(mapping))

                arg = mapping[arg]

            new_args.append(arg)

        result.append((sign, name, tuple(new_args)))

    return frozenset(result)


# Resolution algorithm
def resolution(KB, query):

    # Negate the query
    negated_query = (
        not query[0], query[1], query[2]
    )

    start = [negated_query]

    queue = deque([(start, [])])
    visited = {clause_key(start)}

    counter = 0

    while queue:

        current, proof = queue.popleft()

        for clause in KB:

            counter += 1

            renamed = standardize(
                clause, "_" + str(counter)
            )

            for result in resolve(current, renamed):

                new_proof = proof + [
                    (current, renamed, result)
                ]

                # Empty clause means success
                if not result:

                    for step, (a, b, r) in enumerate(
                        new_proof, 1
                    ):

                        print("\nStep", step)
                        print("Clause 1:", display(a))
                        print("Clause 2:", display(b))
                        print("Resolvent:", display(r))

                    return True

                key = clause_key(result)

                if key not in visited:

                    visited.add(key)

                    queue.append((result, new_proof))

    return False


# Main program
query = pos("Likes", "John", "Peanuts")

print("Query:", display([query]))

if resolution(KB, query):

    print("\nContradiction obtained")
    print("John likes peanuts")
    print("Hence proved!")

else:

    print("Query not proved")