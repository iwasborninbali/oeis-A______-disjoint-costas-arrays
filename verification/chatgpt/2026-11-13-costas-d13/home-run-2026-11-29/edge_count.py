#!/usr/bin/env python3
"""Number of pairs of Costas arrays of order n with no common cell, from the catalogue of enumerate.cpp.
Control against Frank and Dinitz, JCMCC 93 (2015), Table 3.1: |E(G_12)| = 11142006, |E(G_13)| = 29478750.
usage: edge_count.py N [N ...]   (reads catalogues/costasN.bin, N bytes per array)"""
import sys
import numpy as np
for n in map(int, sys.argv[1:]):
    a = np.fromfile('catalogues/costas%d.bin' % n, dtype=np.uint8).reshape(-1, n)
    edges = sum(int((~(a[i + 1:] == a[i]).any(axis=1)).sum()) for i in range(a.shape[0] - 1))
    print('order', n, 'arrays', a.shape[0], 'disjoint pairs', edges)
