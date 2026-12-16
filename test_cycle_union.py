from collections import Counter
from fractions import Fraction
from itertools import permutations
from math import factorial
import unittest
from cycle_union import lower_bound, moments


def enumerate_laws(m):
    laws = Counter()
    for p in permutations(range(m)):
        remaining = set(range(m))
        sums = Counter({0: 1})
        while remaining:
            i = min(remaining)
            k = 0
            while i in remaining:
                remaining.remove(i)
                i = p[i]
                k += 1
            shifted = {size + k: count for size, count in sums.items()}
            sums.update(shifted)
        laws[tuple(sorted(sums.items()))] += 1
    return laws


class Tests(unittest.TestCase):
    def test_exhaustive(self):
        for m in range(8):
            laws = enumerate_laws(m)
            self.assertEqual(sum(laws.values()), factorial(m))
            for mask in range(1 << (m // 2 + 1)):
                T = {i for i in range(m // 2 + 1) if (mask >> i) & 1}
                target = [m - i if i % 2 else i for i in T]
                first = second = Fraction(0)
                good = 0
                for law, count in laws.items():
                    y = Fraction(sum(v for s, v in law if s in T), sum(v for s, v in law))
                    first += count * y
                    second += count * y * y
                    if y:
                        good += count
                self.assertEqual(moments(m, target), (first / factorial(m), second / factorial(m)))
                self.assertLessEqual(lower_bound(m, target), Fraction(good, factorial(m)))

    def test_complements(self):
        self.assertEqual(moments(61, [2, 5]), moments(61, [59, 5, 56, 2, 2]))

    def test_empty(self):
        self.assertEqual(lower_bound(3, []), 0)
        self.assertEqual(lower_bound(0, [0]), 1)

    def test_bad_values(self):
        for args in [(-1, []), (True, []), (4, [-1]), (4, [5]), (3, [1.0])]:
            for fn in moments, lower_bound:
                with self.assertRaises(ValueError):
                    fn(*args)


if __name__ == "__main__":
    unittest.main()
