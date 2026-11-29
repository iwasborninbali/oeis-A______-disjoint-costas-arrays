#!/usr/bin/env python3
"""The guide's check of the roots of the order-13 search (30 Nov 2026), written without the agent's code.

Reads the catalogue the agent's enumerate.cpp wrote (catalogues/costas13.bin: 13 bytes an array, lexicographic
order), applies the eight symmetries of the square to every array, and counts the arrays that are the least of
their orbit. Then compares those indices with the roots the run reports as DONE in n13k12.log.

usage: check_roots.py CATALOGUE.bin LOG
"""
import re, sys

n = 13
b = open(sys.argv[1], "rb").read()
arr = [tuple(b[i:i + n]) for i in range(0, len(b), n)]
assert arr == sorted(arr) and len(set(arr)) == len(arr)
index = {p: i for i, p in enumerate(arr)}
maps = (lambda x, y: (x, y), lambda x, y: (y, n - 1 - x), lambda x, y: (n - 1 - x, n - 1 - y), lambda x, y: (n - 1 - y, x),
        lambda x, y: (y, x), lambda x, y: (n - 1 - x, y), lambda x, y: (x, n - 1 - y), lambda x, y: (n - 1 - y, n - 1 - x))


def images(p):
    out = []
    for f in maps:
        q = [0] * n
        for x, y in enumerate(p):
            a, c = f(x, y)
            q[a] = c
        out.append(tuple(q))
    return out


assert all(q in index for p in arr for q in images(p)), "the catalogue is not closed under the symmetries"
canon = [i for i, p in enumerate(arr) if p == min(images(p))]
log = open(sys.argv[2]).read()
done = sorted(int(m.group(1)) for m in re.finditer(r"^DONE root=(\d+) ", log, re.M))
nodes = sum(int(m.group(1)) for m in re.finditer(r"^DONE root=\d+ nodes=(\d+) ", log, re.M))
print(f"arrays {len(arr)}; closed under the eight symmetries; least of their orbit: {len(canon)}")
print(f"DONE lines {len(done)}, distinct {len(set(done))}; equal to the orbit-least indices: {done == canon}")
print(f"sum of the nodes of the DONE lines: {nodes}")
print("FOUND lines:", len(re.findall(r"^FOUND", log, re.M)), "INTERRUPTED lines:", len(re.findall(r"^INTERRUPTED", log, re.M)))
print(re.search(r"^SUMMARY.*$", log, re.M).group(0))
