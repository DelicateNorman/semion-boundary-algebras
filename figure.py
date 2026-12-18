"""Extract only the four Pauli lists from Fig. 1 of Kwan, Long and Haah v1."""

import tarfile
import re
import hashlib
import sys
import io
import urllib.request
from itertools import permutations
from collections import Counter


def panels():
    data = (
        open(sys.argv[1], "rb").read()
        if len(sys.argv) > 1
        else urllib.request.urlopen(
            "https://arxiv.org/src/2612.04519v1", timeout=40
        ).read()
    )
    assert (
        hashlib.sha256(data).hexdigest()
        == "9531c255ded4e28ac60a9d1f93629590c966b73314db9b2ec871a58f72d7c2c1"
    )
    f = tarfile.open(fileobj=io.BytesIO(data))
    s = f.extractfile("paper2figures/algebra_generators_combined.tex").read().decode()
    for a in re.findall(r"\\begin{scope}\[shift=.*?\](.*?)\\end{scope}", s, re.S)[:4]:
        labels = re.findall(r"\\([vh])e{([0-9.]+)}{([0-9.]+)}{\$(.*?)\$}", a)
        assert len(labels) == 10
        yield {
            (t, int(float(x)), int(float(y)), int(i)): p
            for t, x, y, label in labels
            for p, i in re.findall(r"([XYZ])_([12])", label)
        }


def comm(a, b):
    c = Counter(
        (u - x, v - y)
        for (t, x, y, i), p in a.items()
        for (w, u, v, j), q in b.items()
        if (t, i) == (w, j) and p != q
    )
    return {p for p, v in c.items() if v % 2}


def form():
    a = list(panels())
    return [[comm(x, y) for y in a] for x in a]


def mult(a, b):
    out = set()
    for x, y in a:
        for i, j in b:
            out ^= {(x + i, y + j)}
    return out


def det(a):
    out = set()
    for p in permutations(range(len(a))):
        val = {(0, 0)}
        for i, j in enumerate(p):
            val = mult(val, a[i][j])
        out ^= val
    return out


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("assertions required")
    z = form()
    east = {(1, 0)}
    north = {(0, 1)}

    def adj(p):
        return {(-x, -y) for x, y in p}

    x = east | adj(east)
    y = north | adj(north)
    g = {(0, 0), (-1, 1), (0, 1), (-1, 0)}
    D = [[y, g], [adj(g), x]]
    C = [[set(), north], [east, set()]]
    mat = [D[j] + [adj(v[j]) for v in C] for j in range(2)] + [
        C[j] + D[j] for j in range(2)
    ]

    def shifted(tr):
        return [
            [{(u + i - x, v + j - y) for u, v in mat[a][b]} for b, i, j in tr]
            for a, x, y in tr
        ]

    tr = [(3, 1, 0), (0, 0, 0), (1, 0, -1), (2, 0, 0)]
    assert z == shifted(tr)
    assert det(z) == {(0, 0)}
    print("four panels: matched all translated pairs; determinant 1")
    for row in z:
        print(" ".join(str(sorted(v)) for v in row))
    for i in range(4):
        u = tr.copy()
        a, b, c = u[i]
        u[i] = a, b + 1, c
        assert z != shifted(u)
    print("rejected four erroneous origins")
