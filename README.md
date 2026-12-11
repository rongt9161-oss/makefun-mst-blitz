[![make.fun bounty](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![rank](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/rongt9161-oss/makefun-mst-blitz/rank.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![reward](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/rongt9161-oss/makefun-mst-blitz/reward.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)

# Minimum Spanning Tree Blitz solver

`main.py` — a Python 3.13, standard-library-only minimum spanning tree
solver for the make.fun "Minimum Spanning Tree Blitz: Fastest Solver
Wins" bounty.

It reads the graph from the single file in `/input` (or
`$MAKEFUN_INPUT_DIR`) and writes one line to `/output` (or
`$MAKEFUN_OUTPUT_DIR`): the total weight of a minimum spanning tree,
or `-1` when the graph is not connected.

Approach: Kruskal's algorithm. The input is parsed with
`map(int, data.split())`, edge indices are sorted by weight with the
built-in sort keyed on the weight column, and a union-find with path
halving and union by size picks the tree edges, stopping as soon as
the tree is complete. Weights and the answer are exact Python
integers, so totals past 2^63 print in full.
