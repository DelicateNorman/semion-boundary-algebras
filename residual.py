"""Reduce a proposed trivial stack to the open independence test, or decide it.
Usage: python3 -B residual.py S_count C_count [odd_prime:k ...]
Counts can be negative. Supply one p:k per cyclic odd-prime summand.
"""

from collections import defaultdict
from math import isqrt
import sys


def reduce_stack(s, c, forms):
    a, b = (s + c) % 8, c % 2
    data = defaultdict(list)
    for p, k in forms:
        if p < 3 or any(p % i == 0 for i in range(2, isqrt(p) + 1)) or k % p == 0:
            raise ValueError((p, k))
        data[p].append(k % p)
    if (a + b) % 2:
        return "nontrivial", "half-plane index, prime 2"
    out = []
    for p, row in sorted(data.items()):
        if len(row) % 2:
            return "nontrivial", f"half-plane index, prime {p}"
        det = pow(-1, len(row) // 2, p)
        for k in row:
            det = det * k % p
        if pow(det, (p - 1) // 2, p) != 1:
            out.append(p)
    if a % 4:
        return "nontrivial", "doubling leaves a nonzero semion power"
    if not out:
        return (
            ("nontrivial", "three-fermion theorem")
            if a
            else ("trivial", "zero by relations")
        )
    return "unresolved", (a // 4, out)


def check():
    assert reduce_stack(2, -2, [])[0] == "trivial"
    assert reduce_stack(0, 0, [(3, 1), (3, 1)]) == ("unresolved", (0, [3]))
    assert reduce_stack(4, 0, [(3, 1), (3, 1)]) == ("unresolved", (1, [3]))
    assert reduce_stack(0, 0, [(5, 1), (5, 1)])[0] == "trivial"
    assert reduce_stack(0, 0, [(5, 1), (5, -2)])[0] == "unresolved"
    for s in range(8):
        for c in range(8):
            assert (reduce_stack(s, c, [])[0] == "trivial") == (
                (s + c) % 8 == 0 and c % 2 == 0
            )
    count = 0
    for p in [3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43]:
        for u in range(1, p):
            for v in range(1, p):
                iso = any((u * t * t + v) % p == 0 for t in range(p))
                status = reduce_stack(0, 0, [(p, u), (p, v)])[0]
                assert status == ("trivial" if iso else "unresolved")
                count += 1
    print("64 two-primary cases;", count, "binary forms tested against isotropy")


if __name__ == "__main__":
    if len(sys.argv) == 1:
        if not __debug__:
            raise RuntimeError("assertions required")
        check()
    else:
        print(
            reduce_stack(
                int(sys.argv[1]),
                int(sys.argv[2]),
                [tuple(map(int, a.split(":"))) for a in sys.argv[3:]],
            )
        )
