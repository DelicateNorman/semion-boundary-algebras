"""Check auxiliary flip corrections on small projective translation algebras."""

from itertools import product, permutations

# A function indexed by input signs. Each entry is a root exponent mod 8
# and two ordered normal words, one per copy of the mate hops.
n = 3
bits = range(1 << n)
zero = (0,) * n
unit = (0, zero, zero)
identity = [unit] * len(bits)


def bit(z, i):
    return (z >> i) & 1


def moved(z, w):
    for i in range(n):
        z ^= ((w[1][i] + w[2][i]) % 2) << i
    return z


def mul(a, b):
    out = []
    for z, u in enumerate(b):
        v = a[moved(z, u)]
        phase = u[0] + v[0]
        powers = []
        for left, r in zip(v[1:], u[1:]):
            phase += sum(left[j] * r[i] * k[j, i] for j in range(n) for i in range(j))
            powers.append(tuple(x + y for x, y in zip(left, r)))
        out.append((phase % 8, *powers))
    return out


def swap(a):
    return [(p, y, x) for p, x, y in a]


def flip(j, dressed=True):
    out = []
    for z in bits:
        sign = 1 - 2 * bit(z, j)
        t = sign * sum(bit(z, i) * k[i, j] for i in range(j)) if dressed else 0
        out.append((t % 8, tuple(sign * int(i == j) for i in range(n)), zero))
    return out


def check(order):
    flips = list(map(flip, range(n)))
    # Current action = Ad(v) swap, v swap(v) = identity.
    v = identity

    def theta(a):
        return mul(mul(v, swap(a)), swap(v))

    done = []
    for i in order:
        h = mul(flips[i], theta(flips[i]))
        gate = [h[z] if bit(z, i) else unit for z in bits]
        assert mul(gate, theta(gate)) == identity and gate[0] == unit
        v = mul(gate, v)
        done.append(i)
        assert mul(v, swap(v)) == identity
        for j in done:
            assert theta(flips[j]) == flips[j]
    return v


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("assertions required")
    wrong = 0
    for ab, ac, bc in product([-1, 0, 1], repeat=3):
        k = {(0, 1): ab, (0, 2): ac, (1, 2): bc}
        k.update({(j, i): -s for (i, j), s in k.items()})
        for i, j in product(range(n), repeat=2):
            assert mul(flip(i), flip(j)) == mul(flip(j), flip(i))
            if i == j:
                assert mul(flip(i), flip(i)) == identity
            if i < j and k[i, j]:
                assert mul(flip(i, False), flip(j, False)) != mul(
                    flip(j, False), flip(i, False)
                )
                wrong += 1
        for order in permutations(range(n)):
            check(order)
    print("27 sign matrices x 6 correction orders x 8 input sectors passed")
    print("unphased noncommuting flip pairs rejected", wrong)
