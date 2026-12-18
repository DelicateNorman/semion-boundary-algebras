"""Independent checker: multiply in the parent clock model and reduce after each product.
Coefficients are signed integers times powers of the primitive (4n)th root, divided by powers of two.
"""

from collections import Counter
from functools import lru_cache
from itertools import product

M = {
    "h": [
        ("h", 0, 1, 1),
        ("h", 0, 0, -1),
        ("v", 0, 0, 1),
        ("v", 1, 0, -1),
        ("v", 0, -1, -1),
    ],
    "v": [("h", -1, 1, 1), ("v", -1, 0, 1), ("v", 0, 0, -1)],
}
K = {a: list(t) for a, t in M.items()}
for a, terms in M.items():
    for b, i, j, c in terms:
        K[b].append((a, -i, -j, -c))


def apply(mat, u):
    w = Counter()
    for (s, a, i, j), v in u.items():
        for b, h, k, c in mat[a]:
            w[s, b, i + h, j + k] += c * v
    return w


def star(r):
    i, j = r
    return [("h", i - 1, j, 1), ("h", i, j, -1), ("v", i, j - 1, 1), ("v", i, j, -1)]


def faces(a, i, j):
    return ((i, j), (i - (a == "v"), j - (a == "h")))


def L(s, a, i, j):
    t = Counter({(s, a, i, j): n})
    for r in faces(a, i, j):
        for b, x, y, m in star(r):
            t[s, b, x, y] += m * (n // 2)
    return t


def dot(v, u):
    return sum(v[k] * a for k, a in u.items())


def clean(u):
    return tuple(sorted((k, a) for k, a in u.items() if a))


@lru_cache(maxsize=50000)
def act(u):
    return apply(M, dict(u))


@lru_cache(maxsize=80000)
def normal(key):
    # Choose each K u entry in [0,2n), using KL_n=2n J.
    u = Counter(dict(key))
    c = Counter()
    for (s, a, i, j), b in apply(K, u).items():
        m = b // (2 * n)
        if not m:
            continue
        # J sends h to -v displaced down, v to h displaced left
        t = L(s, "v", i + 1, j) if a == "h" else L(s, "h", i, j + 1)
        for z, val in t.items():
            c[z] += m * val * (1 if a == "h" else -1)
    u.subtract(c)
    key = clean(u)
    # X^(u+c) Z^M(u+c) is the canonical word for u times the condensate,
    # with the reordering phase removed.
    return key, (-2 * dot(act(key), c)) % (4 * n)


@lru_cache(maxsize=100000)
def mul(a, b):
    u = Counter(dict(a))
    v = dict(b)
    u.update(v)
    w, j = normal(clean(u))
    return w, j + 2 * dot(act(a), v)


class Op:
    def __init__(self, data, den=0):
        z = Counter()
        for (a, r), c in data.items():
            k, j = divmod(r, 2 * n)
            z[a, j] += c * (-1 if k % 2 else 1)
        self.t = {k: c for k, c in z.items() if c}
        self.den = den

    def __add__(self, b):
        d = max(self.den, b.den)
        data = Counter()
        for a in (self, b):
            for k, c in a.t.items():
                data[k] += c << (d - a.den)
        return Op(data, d)

    def half(self):
        return Op(self.t, self.den + 1)

    def __neg__(self):
        return Op({k: -c for k, c in self.t.items()}, self.den)

    def __sub__(self, b):
        return self + -b

    def __eq__(self, b):
        return not (self - b).t

    def __mul__(self, b):
        data = Counter()
        for (a, r), c in self.t.items():
            for (u, s), d in b.t.items():
                z, h = mul(a, u)
                data[z, r + s + h] += c * d
        return Op(data, self.den + b.den)

    def adj(self):
        t = Counter()
        for (a, r), c in self.t.items():
            w, j = normal(tuple((k, -v) for k, v in a))
            t[w, j - r + 2 * dot(act(a), dict(a))] += c
        return Op(t, self.den)

    def __pow__(self, p):
        if p < 0:
            return self.adj() ** (-p)
        if p == 0:
            return one
        if p == 1:
            return self
        a = self ** (p // 2)
        return a * a * (self if p % 2 else one)


def phase(r):
    return Op({((), r): 1})


def A(s, a, i, j):
    w, r = normal((((s, a, i, j), 1),))
    return Op({(w, r + n - 1): 1})


def setup(N):
    global n, one, imag
    n = N
    act.cache_clear()
    normal.cache_clear()
    mul.cache_clear()
    one = phase(0)
    imag = phase(n)


def times(A):
    z = one
    for x in A:
        z = z * x
    return z


def G(s, i, j):
    return phase(-2) * times(A(s, a, x, y) ** p for a, x, y, p in star((i, j)))


def S(d):
    return ((one + imag) + (one - imag) * d).half()


def CZ(a, b):
    return (one + a + b - a * b).half()


def ctrl(d, z):
    return ((one + d) + (one - d) * z).half()


def d(i):
    return G(1, i, 0) * G(-1, i, 0)


def f(i):
    return A(1, "v", i, 0) * A(-1, "v", i, 0).adj() * S(d(i - 1)) * S(d(i)).adj()


def t(s, a, i, j):
    if a == "v" and j == 0:
        return (
            ctrl(sgn(s, d(i - 1)), imag * f(i))
            * ctrl(sgn(s, d(i)), imag * f(i + 1))
            * A(s, a, i, j)
        )
    if a == "h" and j == 0:
        return ctrl(sgn(s, d(i)), imag * f(i + 1)) * A(s, a, i, j)
    if a == "h" and j == 1:
        return phase(-s) * ctrl(sgn(s, d(i)), f(i + 1)) * A(-s, a, i, j)
    return A(s if j < 0 else -s, a, i, j)


def sgn(s, z):
    return z if s == 1 else -z


def tg(s, i, j):
    if j == 0:
        return imag * f(i + 1) * G(s, i, j)
    return G(s if j < 0 else -s, i, j)


def sem():
    setup(2)
    assert f(0) == f(0).adj() and f(0) ** 2 == one
    assert f(0) * f(1) == -f(1) * f(0)
    assert tg(1, 0, 0) * tg(-1, 0, 0) == d(0)
    assert t(1, "v", 0, 0) * t(-1, "v", 0, 0).adj() * S(d(-1)) * S(d(0)).adj() == f(1)
    for s in [1, -1]:
        for j in range(-1, 3):
            y = -imag * times(t(s, a, u, v) ** p for a, u, v, p in star((0, j)))
            assert y == tg(s, 0, j), (s, j, "loop")
            for a in "hv":
                z = t(s, a, 0, j)
                assert z * z.adj() == one and z.adj() * z == one
                assert z**2 == times(tg(s, *r) for r in faces(a, 0, j)), (
                    s,
                    j,
                    a,
                    "square",
                )
    print("clock: squares, stars, involutions and bond shift passed")
    pairs = 0
    for a, j in [("h", 0), ("h", 1), ("v", 0)]:
        for s in [1, -1]:
            z = t(s, a, 0, j)
            for b, k, height, r in product("hv", range(-3, 4), range(-1, 3), [1, -1]):
                w = t(r, b, k, height)
                u, v = A(s, a, 0, j), A(r, b, k, height)
                assert z * w == (u * v * u.adj() * v.adj()) * w * z, (
                    a,
                    j,
                    s,
                    b,
                    k,
                    height,
                    r,
                )
                pairs += 1
    print("clock:", pairs, "seam pairs passed")
    for s in (1, -1):
        for a, j in [("h", 0), ("h", 1), ("v", 0)]:
            x = A(s, a, 0, j)
            if j == 1:
                q = phase(-s) * ctrl(sgn(s, d(0)), f(2)) * t(-s, a, 0, j)
            else:
                q = t(s, a, 0, j)
                if a == "h":
                    q = ctrl(sgn(s, d(0)), imag * f(2)) * q
                else:
                    q = (
                        ctrl(sgn(s, d(-1)), imag * f(1))
                        * ctrl(sgn(s, d(0)), imag * f(2))
                        * q
                    )
            # Apply the sign-sector automorphism, splitting by direct conjugation
            pieces = [(one, x)]
            for m in range(-1, 3):
                fm = f(m)
                new = []
                for pref, part in pieces:
                    odd = (part - fm * part * fm).half()
                    new.extend([(pref, part - odd), (pref * f(m + 1), odd)])
                pieces = new
            assert sum((p * w for p, w in pieces), one - one) == q, (
                s,
                a,
                j,
                "square action",
            )
    print("clock: squared truncation equals sign-sector map on six modified generators")


def loop(r, j):
    x, y = r
    return G(j, x, y) * G(j + 1, x, y)


def dress(a, i, j, k):
    p, q = faces(a, i, j)
    if k < 3:
        z = A(k, a, i, j) * A(k + 1, a, i, j).adj()
    if k == 1:
        # attach one extra d_a at p (h) or q (v)
        return S(loop(p, 1)) * S(loop(q, 1)) * loop(p if a == "h" else q, 1) * z
    if k == 2:
        return CZ(loop(p, 1), loop(p, 2)) * CZ(loop(q, 1), loop(q, 2)) * z
    return times(A(s, a, i, j) for s in (1, 2, 3))


def triple():
    setup(2)
    for k in [1, 2, 3]:
        w = times(dress(a, i, j, k) ** b for a, i, j, b in star((0, 0)))
        goal = (
            loop((0, 0), 1)
            if k == 1
            else loop((-1, -1), 2)
            if k == 2
            else times(G(s, 0, 0) for s in (1, 2, 3))
        )
        assert w == (-goal if k != 3 else -imag * goal)
        for a in "hv":
            z = dress(a, 0, 0, k)
            if k != 3:
                assert z == z.adj() and z * z == one
            else:
                assert z * z == times(
                    G(s, *r) for s in [1, 2, 3] for r in faces(a, 0, 0)
                )


def composite(a, i, j, b):
    return A(1, a, i, j) * A(2, a, i, j) ** b


def g4(i, j, b):
    return G(1, i, j) * G(2, i, j) ** b


def D(a, i, j, b=1):
    return composite(a, i, j, b) ** 2 * times(g4(*r, b) for r in faces(a, i, j))


def four():
    setup(4)
    for a in "hv":
        z = D(a, 0, 0)
        assert z == D(a, 0, 0, -1) == z.adj() and z * z == one
        for r, b, x, y in product((1, 2), "hv", range(-2, 3), range(-2, 3)):
            v = A(r, b, x, y)
            mate = ("v", 0, -1) if a == "h" else ("h", -1, 0)
            assert z * v == sgn(-1 if (b, x, y) == mate else 1, v * z)
    for b in [1, -1]:
        g = g4(0, 0, b)
        assert (
            phase(-4) * times(composite(a, i, j, b) ** p for a, i, j, p in star((0, 0)))
            == g
        )
        assert (
            times(D(a, i, j, b) ** p for a, i, j, p in star((0, 0)))
            == g4(-1, -1, b) ** 2
        )
    print("four: common constraints, both star orientations and 200 flip signs passed")


def compare():
    # target = the unshifted panel matrix of Kwan, Long, Haah
    setup(2)
    panels = [("v", 1, 0, 2), ("h", 0, 0, 1), ("v", 0, -1, 1), ("h", 0, 0, 2)]

    def shifted(k, x, y):
        a, i, j, b = panels[k]
        return dress(a, i + x, j + y, b)

    count = 0
    for i, j in product(range(4), repeat=2):
        v = shifted(j, 0, 0)
        for x, y in product(range(-2, 3), repeat=2):
            u = shifted(i, x, y)
            if i == j:
                minus = (abs(x), abs(y)) == ((0, 1) if i % 2 else (1, 0))
            elif i // 2 == j // 2:
                minus = x == y == 0
            elif i % 2 == j % 2:
                minus = False
            else:
                minus = x in (0, 1 if i > j else -1) and y in (0, 1 if i > j else -1)
            assert u * v == sgn(-1 if minus else 1, v * u), (i, j, x, y)
            count += 1
    print(
        "triple: both signed loops, reversed star, and",
        count,
        "translated panel pairs passed",
    )


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("assertions required")
    sem()
    triple()
    compare()
    four()
