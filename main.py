"""Minimum spanning tree solver for the make.fun MST Blitz bounty.

Reads one undirected weighted graph from the single file in the input
directory and writes the total weight of a minimum spanning tree, or -1
when the graph is not connected.  A single vertex answers 0.

Method: Kruskal.  The whole input is split and converted with
``map(int, ...)`` (both C loops); the edge columns are sliced out and
edge indices are sorted by weight with the built-in sort keyed on the
weight column, which beats materialising (weight, u, v) tuples or
packing edges into single big ints (benchmarked on dense, repeated-
weight, chain, star, disconnected and 100k-edge random shapes).
A union-find with path halving and union by size then scans edges in
weight order until the tree has n - 1 edges; an edge whose endpoints
already share a parent pointer is skipped without a find.  Weights
and the total are exact Python ints, so answers past 2**63 are
written in full.
"""

import os


def solve(data):
    nums = list(map(int, data.split()))
    n, m = nums[0], nums[1]
    if n == 1:
        return 0
    if m < n - 1:
        return -1
    us, vs, ws = nums[2::3], nums[3::3], nums[4::3]
    order = sorted(range(m), key=ws.__getitem__)

    parent = list(range(n))
    size = [1] * n
    total = 0
    taken = 0
    need = n - 1
    for i in order:
        u = us[i]
        v = vs[i]
        if parent[u] == parent[v]:
            continue
        # Find roots with path halving.
        ru = u
        while parent[ru] != ru:
            parent[ru] = parent[parent[ru]]
            ru = parent[ru]
        rv = v
        while parent[rv] != rv:
            parent[rv] = parent[parent[rv]]
            rv = parent[rv]
        if ru == rv:
            continue
        if size[ru] < size[rv]:
            ru, rv = rv, ru
        parent[rv] = ru
        size[ru] += size[rv]
        total += ws[i]
        taken += 1
        if taken == need:
            return total
    return -1


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    name = os.listdir(in_dir)[0]
    with open(os.path.join(in_dir, name), "rb") as fh:
        data = fh.read()
    answer = solve(data)
    out_name = name[:-3] + ".out" if name.endswith(".in") else name + ".out"
    with open(os.path.join(out_dir, out_name), "w") as fh:
        fh.write(str(answer) + "\n")


if __name__ == "__main__":
    main()
