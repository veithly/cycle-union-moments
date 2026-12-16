"""Exact probabilities and lower bounds for unions of random permutation cycles."""
from fractions import Fraction


def _check_m(m):
    if type(m) is not int or m < 0:
        raise ValueError("m must be a nonnegative integer")


def _sizes(m, targets):
    folded = set()
    for t in targets:
        if type(t) is not int or not 0 <= t <= m:
            raise ValueError("targets must be integers between zero and m")
        folded.add(min(t, m - t))
    return sorted(folded)


def _tables(m):
    # [x^j](1 - 4x)^(-1/2) and [x^j](1 - 8x)^(-1/4).
    # Integrality also follows from (1 - 8x)^(-1/4) being a composition:
    # B(x) = (1 - 4x)^(-1/2); then B((1 - sqrt(1 - 8x))/4).
    half, quarter = [1], [1]
    for j in range(1, m + 1):
        half.append(half[-1] * (4 * j - 2) // j)
        quarter.append(quarter[-1] * (8 * j - 6) // j)
    return half, quarter


def moments(m, targets):
    """Return E[Y], E[Y**2] as Fractions for the folded colouring experiment.

    Independently select each cycle with probability one half. Y is the
    conditional probability, given the permutation, that the total selected
    length belongs to the set {min(t, m-t) : t in targets}.
    """
    _check_m(m)
    sizes = _sizes(m, targets)
    half, quarter = _tables(m)
    mean = sum(half[s] * half[m - s] for s in sizes)
    second = 0
    for i, s in enumerate(sizes):
        for t in sizes[:i + 1]:
            cross = sum(quarter[z] * quarter[s - z] * quarter[t - z] *
                        quarter[m - s - t + z] for z in range(t + 1))
            second += cross if s == t else 2 * cross
    return Fraction(mean, 4 ** m), Fraction(second, 8 ** m)


def lower_bound(m, targets):
    """Bound the chance some union has a requested size, counting each outcome once."""
    _check_m(m)
    sizes = _sizes(m, targets)
    if not sizes:
        return Fraction(0)
    if sizes[0] == 0:
        return Fraction(1)
    first, second = moments(m, sizes)
    return first ** 2 / second
