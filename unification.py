def is_variable(x):
    return x in ["x", "y", "z", "u", "v", "w"]


def substitute(x, subst):
    if isinstance(x, tuple):
        return tuple(substitute(t, subst) for t in x)

    if x in subst:
        return substitute(subst[x], subst)

    return x


def occurs(var, term, subst):
    term = substitute(term, subst)

    if var == term:
        return True

    if isinstance(term, tuple):
        return any(occurs(var, t, subst) for t in term)

    return False


def unify(a, b, subst):

    a = substitute(a, subst)
    b = substitute(b, subst)

    if a == b:
        return subst

    if is_variable(a):
        if occurs(a, b, subst):
            return None
        subst[a] = b
        return subst

    if is_variable(b):
        if occurs(b, a, subst):
            return None
        subst[b] = a
        return subst

    if isinstance(a, tuple) and isinstance(b, tuple):

        if a[0] != b[0] or len(a) != len(b):
            return None

        for x, y in zip(a[1:], b[1:]):
            subst = unify(x, y, subst)

            if subst is None:
                return None

        return subst

    return None


# Main program
expr1 = ("Eats", "x", "Apple")
expr2 = ("Eats", "Riya", "y")

result = unify(expr1, expr2, {})

if result is not None:
    result = {k: substitute(v, result)
              for k, v in result.items()}
    print("Unification Successful")
    print("MGU:", result)
else:
    print("Unification Failed")