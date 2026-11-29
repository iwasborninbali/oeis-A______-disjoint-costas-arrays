# Verification certificate

## Claim

- D(n) = 1, 2, 2, 4, 4, 6, 6, 8, 8, 10, 10, 12, 11 for n = 1, ..., 13, where D(n) is the largest number of pairwise
  cell-disjoint Costas arrays of order n.
- The part that is ours: D(13) <= 11, that is, no 12 pairwise disjoint Costas arrays of order 13 exist. With the
  published lower bound 11 (Frank and Dinitz 2015) this gives D(13) = 11. D(1), ..., D(12) are published (Dinitz,
  Östergård and Stinson 2012) and are reproduced here.

## Evidence

| What | Program | Author and date | Coverage | Result |
|---|---|---|---|---|
| Producer and separate checker | `programs/small.py`, `verification/small_check.py` | OpenAI Codex, 2026-11-13, separately written | Orders 1–8, without any symmetry reduction; each regenerates its own permutations | Both compute 1,2,2,4,4,6,6,8 |
| Producer | `programs/clique_fast.cpp` and `programs/local_fast.hpp` | Lab GPT-6.1 Sol research agent, 2026-11-11 | Order-13 size-12 exclusion search | Source reports a complete trace: 2,249,110,973 nodes over 1,616 roots |
| Witness check | `verification/check_witness.py` | Lab GPT-6.1 Sol independent session, 2026-11-11 | Orders 9–13, sizes 8,10,10,12,11 | All five valid |
| Catalogue enumeration | `verification/enumerate.cpp`, `verification/compare_catalogue.py` | Lab GPT-6.1 Sol independent session 2026-11-11; comparison OpenAI Codex 2026-11-13 | Orders 9,11,13 | Full regenerated sets equal source catalogue |
| Independent trace checker | `verification/check_trace.cpp` | Lab GPT-6.1 Sol independent session, 2026-11-11 | Complete no-9 and no-11 proof trees | Both verified here |
| Independent trace checker | `verification/check_trace.cpp` | Lab GPT-6.1 Sol independent session, 2026-11-11 | No-12 order-13 proof tree | Source reports full independent audit; not replayed here |
| **Independent recount, complete** | `verification/chatgpt/2026-11-13-costas-d13/result/exact.cpp` and `enumerate.cpp` | A ChatGPT agent, 2026-11-13 (thread `verify-costas-d13`), written from the definition, with its own enumeration of the catalogue; run by the lab's guide at the lab's server, 29 Nov 2026 | Order 13, 12 arrays: all 1,616 roots, from scratch | **EXHAUSTED: 1,616 of 1,616 roots, no family found, 29,305,257,116 nodes, 62,802 s on five threads** (`verification/chatgpt/2026-11-13-costas-d13/home-run-2026-11-29/n13k12.log`) |
| Controls of the recount's program | the same `exact.cpp` | run by the guide, 29 Nov 2026 | Orders 2–12 and order 13 with 11 arrays | D(2..12) = 2,2,4,4,6,6,8,8,10,10,12 reproduced: for odd n the search for n arrays is exhausted and n - 1 are found; for even n, n are found; 11 arrays found at order 13 (`verification/chatgpt/2026-11-13-costas-d13/home-run-2026-11-29/small.log`) |

The small programs share no code or generated data. The lab's first producer and the recount are two programs by
different agents of different model families; they share the definition and nothing else: the recount enumerates its
own catalogue (12,828 arrays at order 13, as the first producer's source catalogue and as A008404), uses another
search (a clique search bounded by a proper colouring and by the row pigeonhole) and visits about thirteen times as
many nodes.

## Why 1,616 roots are enough

The eight symmetries of the square map Costas arrays to Costas arrays and disjoint pairs to disjoint pairs. Suppose
a set S of 12 pairwise disjoint arrays of order 13 exists. Among all arrays of all eight images g(S), take the
lexicographically least: A = g0(B) with B in S. Then A is the least member of g0(S). It is also the least of its own
orbit, because every image h(A) = (h g0)(B) lies in the set (h g0)(S) and was therefore among the arrays compared.
So some set of 12 pairwise disjoint arrays has, as its least member, an array that is least in its orbit, and its
other 11 members come later in the lexicographic catalogue. The program searches exactly this: for each array r
that is least in its orbit, 11 pairwise disjoint arrays among those with index greater than r that are disjoint from
r (`exact.cpp`, line 73 for the roots, line 163 for the candidates). A root is written as DONE only after its search
has returned without a stop, and the summary says EXHAUSTED only when every root is DONE and nothing was found
(lines 260 to 268).

## Replayed for this repository

2026-11-13, Darwin arm64, Python 3.14.6. The exact commands and expected outputs are in README; outputs are in
`verification/logs/`. Both independent small solvers agreed. Enumerated and compared catalogues: 760, 4368, 12828
arrays for orders 9, 11, 13 respectively. Five witnesses passed. No-9 and no-11 proof checks returned verified, with
2,036 and 1,678,389 nodes. The large trace of the first producer was not opened.

29 Nov 2026, the lab's server (6 cores, 12 GB, Ubuntu 24.04, g++ 13.3.0), folder `~/research/costas-agent-run`:

```sh
g++ -std=c++20 -O3 -march=native enumerate.cpp -o enumerate     # the agent's build lines (its REPORT.md), unchanged
g++ -std=c++20 -O3 -march=native -fopenmp exact.cpp -o exact    # exact.cpp: the file of the agent's branch, sha256 2d9bb938...c7fa2
./exact 13 12 10000000 5                                        # 12 arrays at order 13, five threads, no effective time cap
```

The catalogues `costas1.bin` to `costas13.bin` were written by `enumerate` (its output: `enumerate.log` in the run's
folder; 12,828 arrays at order 13).

Started 2026-11-29 01:46:57 UTC, ended 19:13:39 UTC. The last line of `verification/chatgpt/2026-11-13-costas-d13/home-run-2026-11-29/n13k12.log`:
`SUMMARY n=13 k=12 status=EXHAUSTED completed_roots=1616 total_roots=1616 reused=0 started=1616
nodes_this_run=29305257116 wall_seconds=62802.2`. No checkpoint of the agent's own container was used (its run there
had stopped at 821 roots). Hashes of the sources, the binaries, the two largest catalogues and the log:
`verification/chatgpt/2026-11-13-costas-d13/home-run-2026-11-29/SHA256SUMS`. The agent's delivery was merged from the branch `chatgpt/2026-11-13-costas-d13` after its manifest
was checked (39 of 39 files).

## Not covered

- The first producer's trace (379 MB, archived on Zenodo) was not replayed here; its audit is a report of the
  source. The claim no longer rests on it alone.
- No search at order 13 without the symmetry reduction was made (about eight times the work). The reduction is
  argued above; it is exercised by the same program at orders 3, 5, 7, 9 and 11, where it must exhaust and does,
  and the values for orders 1 to 8 are also computed by two small programs that use no reduction.
- Both order-13 searches assume that the catalogue holds every Costas array of order 13. Two programs by different
  authors enumerate 12,828, the published number.
- Each of the two complete searches ran once, on one machine each. They are different programs on different
  machines; a fault of hardware or compiler would have to strike both in the same direction.
- This is a computation, not a machine-checked proof. No formula and no term beyond 13 is claimed.

## Guide's independent check

By the lab's guide (Claude), 29 and 30 Nov 2026, on the lab's server:

- `exact.cpp` and `enumerate.cpp` read line by line: the catalogue is every Costas permutation once, in
  lexicographic order; the roots, the candidates and the two bounds are as described above; nothing else prunes.
- `verification/chatgpt/2026-11-13-costas-d13/home-run-2026-11-29/check_catalogue.py` (the guide's): every array of every catalogue is a permutation with all displacement
  vectors distinct, tested from the definition; strictly increasing; equal to a brute force for n <= 7; the counts
  are those of A008404 up to 13.
- `verification/chatgpt/2026-11-13-costas-d13/home-run-2026-11-29/check_roots.py` (the guide's, without the agent's code): the order-13 catalogue is closed under the eight
  symmetries; exactly 1,616 arrays are least in their orbit; the 1,616 roots the log reports as DONE are exactly
  these; the nodes of the DONE lines sum to the summary's 29,305,257,116; no FOUND and no INTERRUPTED line
  (`verification/chatgpt/2026-11-13-costas-d13/home-run-2026-11-29/check_roots.log`).
- `verification/chatgpt/2026-11-13-costas-d13/home-run-2026-11-29/edge_count.py` (the guide's): the numbers of disjoint pairs, 11,142,006 at order 12 and 29,478,750 at order
  13, equal Table 3.1 of Frank and Dinitz (2015), read from the paper on 29 Nov 2026. So "disjoint" here is their
  relation, on the same arrays.
- The run itself: started and watched by the guide; the log was read at its end before anything was written here.

## Verdict

complete — D(13) <= 11 has been established by two complete searches written independently, the second replayed in
full on the lab's server with the guide's own checks of its catalogue, its roots and its log; the lower bound 11 has
a checked witness.
