# First-Order Logic - Forward Chaining

# Initial facts
facts = {
    ("American", "Robert"),
    ("Missile", "T1"),
    ("Owns", "A", "T1"),
    ("Enemy", "A", "America")
}


# Rules: (premises, conclusion)
rules = [

    # Rule 1: Missiles are weapons
    (
        [("Missile", "x")],
        ("Weapon", "x")
    ),

    # Rule 2: Robert sold missiles to A
    (
        [
            ("Missile", "x"),
            ("Owns", "A", "x")
        ],
        ("Sells", "Robert", "x", "A")
    ),

    # Rule 3: Enemies are hostile
    (
        [("Enemy", "x", "America")],
        ("Hostile", "x")
    ),

    # Rule 4: Crime rule
    (
        [
            ("American", "p"),
            ("Weapon", "q"),
            ("Sells", "p", "q", "r"),
            ("Hostile", "r")
        ],
        ("Criminal", "p")
    )
]


# Check whether a term is a variable
def is_variable(term):
    return term in ["x", "y", "z", "p", "q", "r"]


# Match a premise with a known fact
def unify(premise, fact, subst):

    if premise[0] != fact[0]:
        return None

    if len(premise) != len(fact):
        return None

    subst = subst.copy()

    for a, b in zip(premise[1:], fact[1:]):

        if is_variable(a):

            if a in subst and subst[a] != b:
                return None

            subst[a] = b

        elif a != b:
            return None

    return subst


# Apply substitution to a conclusion
def substitute(statement, subst):

    return tuple(
        subst.get(term, term)
        for term in statement
    )


# Find substitutions satisfying all premises
def match_premises(premises, facts, subst):

    if not premises:
        return [subst]

    results = []

    for fact in sorted(facts):

        new_subst = unify(
            premises[0], fact, subst
        )

        if new_subst is not None:

            results.extend(
                match_premises(
                    premises[1:],
                    facts,
                    new_subst
                )
            )

    return results


# Display a fact
def display(fact):

    return fact[0] + "(" + ", ".join(fact[1:]) + ")"


# Forward Chaining algorithm
def forward_chaining(facts, rules, query):

    facts = facts.copy()

    if query in facts:
        return True

    iteration = 1

    while True:

        new = set()

        print("\nIteration:", iteration)

        for premises, conclusion in rules:

            substitutions = match_premises(
                premises, facts, {}
            )

            for subst in substitutions:

                new_fact = substitute(
                    conclusion, subst
                )

                if new_fact not in facts and new_fact not in new:

                    new.add(new_fact)

                    print("Derived:", display(new_fact))

                    if new_fact == query:
                        return True

        if not new:
            return False

        facts.update(new)

        iteration += 1


# Main program
query = ("Criminal", "Robert")

print("Initial Facts:")

for fact in sorted(facts):
    print(display(fact))

print("\nQuery:", display(query))

result = forward_chaining(facts, rules, query)

if result:
    print("\nQuery Proved!")
    print(display(query), "is TRUE")

else:
    print("\nQuery Not Proved")