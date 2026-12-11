# Minimum Spanning Tree Blitz — Fastest Solver

[![make.fun](https://img.shields.io/badge/make.fun-bounty-blue)](https://make.fun/r/gxfzhvwe)

Exact MST solver in pure Python 3.13 (standard library only). Reads one
graph from the single file in the input directory and writes the exact
total weight of its minimum spanning tree — or `-1` when the graph is
not connected — to the matching file in the output directory.

## Algorithm

Kruskal's algorithm: edges sorted by exact integer weight, scanned with
a union-find structure (path halving, union by size). The number stream
is parsed lazily (`map(int, data.split())`), self-loops are dropped
while parsing, and the find step is inlined in the scan loop, so the
whole run stays fast even at the limits (50,000 vertices, 100,000
edges). Weights are arbitrary-precision integers, so totals past 2^63
and weights up to 2^62 − 1 are exact.

## Files

- `main.py` — the solver (entrypoint)
- `LICENSE` — MIT

---

Built for the [make.fun](https://make.fun/r/gxfzhvwe) bounty.
