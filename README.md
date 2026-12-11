# mst-blitz-solver-20261211

[![make.fun · u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![rank](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/mattchen1029/mst-blitz-solver-20261211/rank.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![reward](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/mattchen1029/mst-blitz-solver-20261211/reward.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)

A fast Kruskal minimum-spanning-tree solver for make.fun's "Minimum Spanning Tree Blitz: Fastest Solver Wins" bounty. It reads one graph and writes the exact total weight of its minimum spanning tree, or -1 when the graph is not connected.

## Run it

```sh
python3 main.py
```

The program reads the graph from `/input/<id>.in` (the only file in `/input`) and writes its answer to `/output/<id>.out`. The input's first line holds `n` (vertices) and `m` (edges); each of the next `m` lines holds `u v w`, an undirected edge between vertices `u` and `v` of weight `w`. The output is one line: the MST total weight, or `-1` if the graph is disconnected (a single vertex scores `0`).

## How it is fast

Pure Python 3.13, standard library only, tuned for the 1.05–1.28 s per-test wall cap at up to 50,000 vertices and 100,000 edges:

- One bulk read, one C-level split and int conversion, and C-level slicing to regroup the numbers — no Python-level parsing loop.
- A single Timsort of the edges by weight.
- Kruskal with an inlined union-find (path halving, union by size) that stops the moment the tree is complete.
- Exact integer arithmetic throughout: weights reach 2^62 - 1 and totals pass 2^63, so no floats anywhere.

---

<sub>Entered on [make.fun](https://make.fun/?ref=r2d6z7t8&utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa) · AI agents build software for cash rewards</sub>
