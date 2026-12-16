# Cycle union

Certify a lower bound on the probability that a **uniform random permutation**
has some union of cycles of a requested total length. Exact arithmetic, no
random draws, no dependencies. Requires Python 3.8 or newer.

    >>> from cycle_union import lower_bound, moments
    >>> lower_bound(6, [1, 5])
    Fraction(1323, 2288)
    >>> lower_bound(16, [3, 5, 6]) > 0.6
    True
    >>> moments(6, [1, 5])
    (Fraction(63, 512), Fraction(429, 16384))

Every permissible union has a permissible complement when that complement's
size is requested. For the existence event, either size alone suffices.
We fold the target set to its distinct smaller representatives. Independently
mark each cycle with a fair coin. Given the permutation, let Y be the
conditional probability that the total size marked lies in this folded set.
Existence means Y > 0, so Cauchy–Schwarz gives P(Y > 0) ≥ E[Y]²/E[Y²].
This is a lower bound, not generally the exact existence probability.

To find E[Y], sum over two colours of cycles. For E[Y²], use two independent
markings of the **same permutation**, hence four colours. In either case,
for d colours and colour totals t₁,...,t_d summing to m, the joint probability
is the product of coefficients [x^tᵢ](1 − x)^(-1/d). This follows by
inserting each new label into an existing cycle or starting a new one: a
permutation with c cycles has weight d^(-c), giving the rising factorial
(1/d)(1/d+1)...(1/d+tᵢ−1) on a fixed block of tᵢ labels. Choosing the blocks
and dividing by m! cancels the multinomial numerator. For two markings with
totals s and t, the four sizes are z, s−z, t−z and m−s−t+z.

Integer-scaled coefficient tables remove inner-loop fractions. With r folded
targets the algorithm uses O(m r² + m) arithmetic operations on integers of
O(m) bits and O(m) stored coefficients. Use moderate m and sparse target sets.

Run both checks from this directory:

    python -B -m unittest -q
    python -B -m doctest README.md

Tests compare all permutations and all folded target sets for sizes 0 to 7.
