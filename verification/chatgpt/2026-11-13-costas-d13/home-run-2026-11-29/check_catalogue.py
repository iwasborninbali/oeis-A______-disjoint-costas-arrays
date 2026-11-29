#!/usr/bin/env python3
"""The guide's check of the agent's catalogues (29 Nov 2026): every array is a permutation with the Costas property
(tested from the definition: all displacement vectors distinct), the arrays are distinct and in increasing
lexicographic order (the canonical-root argument of exact.cpp needs that order), and the counts are those of A008404
as printed in the task. For n <= 7 the catalogue is also compared with a brute force over all permutations."""
import sys
from itertools import permutations
want = [1, 2, 4, 12, 40, 116, 200, 444, 760, 2160, 4368, 7852, 12828]
def costas(p):
    n = len(p); seen = set()
    for i in range(n):
        for j in range(i + 1, n):
            v = (j - i, p[j] - p[i])
            if v in seen: return False
            seen.add(v)
    return True
for n in range(1, 14):
    b = open(f"catalogues/costas{n}.bin", 'rb').read()
    assert len(b) % n == 0
    arr = [tuple(b[i:i + n]) for i in range(0, len(b), n)]
    assert len(arr) == want[n - 1], (n, len(arr))
    assert all(sorted(p) == list(range(n)) and costas(p) for p in arr), n
    assert all(arr[i] < arr[i + 1] for i in range(len(arr) - 1)), (n, "not strictly increasing")
    if n <= 7:
        assert arr == [p for p in permutations(range(n)) if costas(p)], n
    print(f"n = {n}: {len(arr)} arrays, all Costas permutations, strictly increasing" + ("; equals the brute force" if n <= 7 else ""))
print("CATALOGUES PASS")
