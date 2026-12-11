"""Minimum spanning tree solver for the make.fun MST blitz bounty.

Reads one graph from the single file in the input directory
($MAKEFUN_INPUT_DIR, default /input) and writes the exact total weight
of its minimum spanning tree -- or -1 when the graph is not connected --
to the matching file in the output directory ($MAKEFUN_OUTPUT_DIR,
default /output).

Algorithm: Kruskal's algorithm over the edges sorted by exact integer
weight, with a union-find structure (path halving, union by size).
Weights are arbitrary-precision Python ints, so totals past 2**63 and
weights up to 2**62 - 1 are handled exactly. Loops can never join a
tree, so they are dropped while parsing; duplicate edges are kept and
the lightest copy wins naturally. The find step is inlined in the scan
loop and the number stream is consumed lazily to keep both the parse
and the scan tight: on the shipped practice case (17,600 vertices,
50,600 edges) the whole run, interpreter start included, takes about
0.2 s on this machine.
"""

import os


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")

    names = os.listdir(in_dir)
    in_path = os.path.join(in_dir, names[0])
    with open(in_path, "rb") as f:
        data = f.read()

    # Lazy int stream: no intermediate list of all numbers is built.
    it = map(int, data.split())
    n = next(it)
    next(it)  # m, the edge count; the stream simply ends after it

    # (weight, u, v) triples, loops dropped; sorted() orders by weight.
    edges = [(w, u, v) for u, v, w in zip(it, it, it) if u != v]
    edges.sort()

    parent = list(range(n))
    size = [1] * n
    par = parent
    sz = size

    total = 0
    taken = 0
    need = n - 1
    for w, u, v in edges:
        # find(u) with path halving, inlined
        while par[u] != u:
            par[u] = par[par[u]]
            u = par[u]
        ru = u
        # find(v) with path halving, inlined
        while par[v] != v:
            par[v] = par[par[v]]
            v = par[v]
        if ru != v:
            if sz[ru] < sz[v]:
                ru, v = v, ru
            par[v] = ru
            sz[ru] += sz[v]
            total += w
            taken += 1
            if taken == need:
                break

    answer = total if taken == need else -1

    stem = os.path.splitext(names[0])[0]
    out_path = os.path.join(out_dir, stem + ".out")
    with open(out_path, "w") as f:
        f.write(str(answer))
        f.write("\n")


if __name__ == "__main__":
    main()
