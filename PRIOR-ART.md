# Prior art

OEIS searches on 2026-11-13 through `https://oeis.org/search` with `fmt=json`; null means zero results. Requests were spaced by at least one second.

| Exact query | Results |
|---|---:|
| `1,2,2,4,4,6,6,8,8,10,10,12,11` | 0 |
| `2,2,4,4,6,6,8,8,10,10,12,11` | 0 |
| `2,4,4,6,6,8,8,10,10,12,11` | 0 |
| `disjoint Costas arrays` | 3: A008404, A000225, A001047 |
| `Costas Latin squares` | 4: A000051, A002450, A002623, A014551 |

A008404 counts all Costas arrays, rather than maximum disjoint families; the other keyword matches are unrelated arithmetic sequences. Prefix searches with one and two initial values removed cover obvious shifts. No search establishes priority.

- J. H. Dinitz, P. R. J. Östergård, D. R. Stinson, [*Packing Costas Arrays*](https://arxiv.org/abs/1102.1332), Journal of Combinatorial Mathematics and Combinatorial Computing (2012), Table 1: published D(1)–D(12), and D(13) ≤ 12. Our small-order computations reproduce already published values, not new discoveries.
- Morgan R. Frank and Jeffrey H. Dinitz, [*On Maximal Partial Costas Latin Squares*](https://site.uvm.edu/jdinitz/files/2021/04/costasPaper.jcmcc_.pdf), JCMCC 93 (2015), 23–32, Table 3.1: D(1)–D(12), and the interval 11–12 at order 13. The published table's order-2 number of arrays is a misprint (1 instead of 2), not a different value of D(2).
- J. K. Beard et al., [searched Costas catalogue archive](https://jameskbeard.com/Files_for_download/Costas_folder_Searches.zip), and Silverman, Vickers and Mooney, *On the number of Costas arrays as a function of array size*, Proceedings of the IEEE 76 (1988), 851–853, [DOI 10.1109/5.7156](https://doi.org/10.1109/5.7156): searched arrays and historical enumeration. The complete order-13 catalogue was independently regenerated here, so the exclusion no longer relies only on a historical completeness assertion.

The accelerated source report conditioned its conclusion on catalogue completeness because it did not itself enumerate all permutations; the later independent enumeration in the source root README did so and matched the catalogue. The source reports a complete trace audit, but its additional independent solver checked only 35 heavy roots at order 13. Any historical novelty for D(13)=11 remains subject to literature review.

The two primary papers can be fetched with `python3 programs/fetch_papers.py /tmp/costas-papers`; the script checks recorded SHA-256 hashes.

## Literature search of 29 November 2026 (`athanor-oeis/LITERATURE-SEARCH.md`)

**Claim sheet.** D(1..13) = 1, 2, 2, 4, 4, 6, 6, 8, 8, 10, 10, 12, 11: the maximum number of pairwise disjoint
Costas arrays of order n. Fingerprints: the terms; 12828 arrays of order 13. Sentinels (withheld from the agent):
Dinitz, Östergård and Stinson, Packing Costas arrays (arXiv:1102.1332); Frank and Dinitz, JCMCC 93 (2015).

**Passes.** (1) A ChatGPT agent, blind brief: `prior-art/2026-11-29-chatgpt/` (`REPORT.md` verbatim, with
`IDENTIFIERS.md`). It found both sentinels (its F2, F3) and an earlier public presentation of the first twelve
values (Stinson, December 2010). (2) The guide: 16 queries, `prior-art/2026-11-29-guide/`.

**Findings resolved by the guide.** Frank and Dinitz (2015), Table 3.1 (the PDF read on 29 Nov 2026, SHA-256
131d94036de68b75...): order 12: 7852 arrays, 11142006 disjoint pairs, maximum 12; order 13: 12828 arrays, 29478750
disjoint pairs, maximum "11-12", maximal families of sizes 7, 8, 10, 11; the authors ran one machine "for over two
months" for the table. **Control made from it:** the catalogue our run uses gives exactly 11142006 disjoint pairs
at order 12 and 29478750 at order 13 (the guide's `edge_count.py`, numpy, 29 Nov 2026), so our graph is the
published graph.

Reported by the agent and not opened by the guide: M. Frank's honours thesis "Enumerating Costas Latin Squares"
(University of Vermont, 2012), which could move the lower bound D(13) >= 11 from 2015 to 2012 and was not reachable;
Jin, Lv, Ge, Ma and Zhang (SAT 2021) on Costas Latin squares of even orders up to 10; Etzion's constructions. No
source was found that decides order 13.

**Verdict: `partly-known`.** D(1..12) are published (Dinitz, Östergård and Stinson 2012; presented in 2010), and
11 <= D(13) <= 12 is published (Frank and Dinitz 2015). D(13) = 11, that is, the exclusion of twelve disjoint
arrays: `not-found` in the sources and queries listed, as of 29 Nov 2026. The sequence is not in the OEIS (A008404
counts the arrays).

**What follows.** If the run at the lab's server ends with every root exhausted, the sequence can be submitted as
a new entry with D(13) = 11; its references name the two papers for the first twelve terms and for the interval at
13.

**Limits.** Frank's thesis was not read. Google Scholar, Semantic Scholar and MathSciNet were not reached.
