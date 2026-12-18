"""Enumerate the finite checks of sections 7-9; all phase exponents modulo eight."""

from itertools import product


def e(a, i, s, y=0):
    return a, i, s, y


def ch(z):  # changes of d
    a, i, s, y = z
    if a == "l" or a == "u":
        return {i}
    if a == "v":
        return {i - 1, i}
    return set()


def conj(z, j, d):  # X F_j X^-1
    a, i, s, y = z
    if a == "l" and j in (i, i + 1):
        return s * d[i]
    if a == "u" and j in (i, i + 1):
        return (-1 if i == j else 1) * s * d[i]
    if a == "v":
        if j == i - 1:
            return s * d[i - 1]
        if j == i + 1:
            return s * d[i]
        if j == i:
            return d[i] * d[i - 1]
    return 1


def trans(z, d):
    a, i, s, y = z
    if a == "l":
        return (2, [i + 1]) if s * d[i] < 0 else (0, [])
    if a == "u":
        return -s, ([i + 1] if s * d[i] < 0 else [])
    if a == "v":
        indices = [j + 1 for j in (i - 1, i) if s * d[j] < 0]
        return 2 * len(indices), indices
    return 0, []


def flip(d, z):
    return {j: (-v if j in ch(z) else v) for j, v in d.items()}


def swap(z):
    a, i, s, y = z
    return (a, i, (-s if a == "u" else s), y)


def word(seq, d):
    init = d
    m = 0
    fs = set()
    history = []
    for z, p in seq:
        if p < 0:
            history.append((swap(z), -1))
            df = flip(d, z)
        else:
            df = d
        r, indices = trans(z, df)
        m += p * r
        for j in indices[::p]:
            w = init
            for h, b in history:
                if b < 0:
                    w = flip(w, h)
                if conj(h, j, w) == -1:
                    m += 4
                if b > 0:
                    w = flip(w, h)
            if j + 1 in fs:
                m += 4
            fs ^= {j}
        if p > 0:
            history.append((swap(z), 1))
        d = flip(d, z)
    return m % 8, sorted(fs)


def trial():
    ns = nt = 0
    for b in product((-1, 1), repeat=2):
        d = dict(zip(range(-1, 1), b))
        for s in (1, -1):
            for a in ("l", "u", "v"):
                z = e(a, 0, s)
                r, indices = word([(z, 1), (z, 1)], d)
                js = {"l": [0], "u": [0], "v": [-1, 0]}[a]
                exp = 2 * len(js) + 4 * (a == "u" and d[0] == -1)
                assert (r, indices) == (exp % 8, [j + 1 for j in js]), (
                    "square",
                    b,
                    z,
                    r,
                    indices,
                    exp,
                )
                ns += 1
            for a in ("l", "u"):
                z0 = e(a, -1, s)
                z = e(a, 0, s)
                v = e("v", 0, s)
                if a == "l":
                    out = word([(z0, 1), (z, -1), (v, -1)], d)
                    want = (2, [1])
                else:
                    out = word([(z0, 1), (z, -1), (v, 1)], d)
                    # V_s = D^s V_-s = (S(d-1)^dagger S(d0))^s F0 V_-s
                    # moving D^s through the two h factors alone gives +1
                    want = ((s * ((1 - d[-1]) - (1 - d[0]))) % 8, [0])
                assert out == want, ("star", b, s, a, out, want)
                nt += 1

        assert word([(e("v", 0, 1), 1), (e("v", 0, -1), -1)], d) == (4, [0, 1])
    return ns, nt


def pair():
    n = 0
    for a, b in product("luv", repeat=2):
        for s, r in product((1, -1), repeat=2):
            for i in range(-3, 4):
                x = e(a, 0, s)
                y = e(b, i, r)
                k = (
                    (s * r) * ((a == "u" and b == "l") - (b == "u" and a == "l"))
                    if i == 0
                    else 0
                )
                k += (
                    s
                    * r
                    * (
                        (a == "u" and b == "v" and i in (0, 1))
                        - (a == "v" and b == "u" and i in (-1, 0))
                    )
                )
                js = sorted(ch(x) | ch(y))
                for w in product((-1, 1), repeat=len(js)):
                    d = dict(zip(js, w))
                    o, indices = word([(x, 1), (y, 1)], d)
                    p, h = word([(y, 1), (x, 1)], d)
                    # Original vs bare u,l phase ratio: -i for equal copy signs, +i for opposite.
                    assert indices == h and (o - p + 2 * k) % 8 == 0, (
                        "failure",
                        a,
                        b,
                        s,
                        r,
                        i,
                        d,
                        o,
                        p,
                        indices,
                        h,
                    )
                    n += 1
    return n


def negatives():
    global trans
    base = trans

    def mutate(z, d):
        r, x = base(z, d)
        if z[0] == which:
            if style == "phase":
                r += 1
            elif style == "reverse":
                x = x[::-1]
            else:
                x = []
        return r, x

    for which, style in [(c, f) for c in "luv" for f in ("phase", "drop")] + [
        ("v", "reverse")
    ]:
        trans = mutate
        try:
            trial()
            pair()
        except AssertionError:
            print("rejected", which, style)
        else:
            raise RuntimeError("invalid formula passed")
        finally:
            trans = base


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("assertions required")
    print(
        "squares and signed stars",
        trial(),
        "bond shifts 4, ordered pair sectors",
        pair(),
    )
    negatives()
