# mst-blitz-solver

[![make.fun · u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![rank](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/nimonandang15/mst-blitz-solver/rank.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![reward](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/nimonandang15/mst-blitz-solver/reward.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)

A fast exact minimum-spanning-tree solver in pure Python 3.13 (standard library only), built for make.fun's "Minimum Spanning Tree Blitz: Fastest Solver Wins" bounty.

## How it works

Kruskal's algorithm, tuned for the 1.05–1.28 s per-test wall clock:

- **Fast parsing** — the whole input is read as bytes and split once; `map(int, ...)` converts all numbers in C, and edges are built as `(weight, u, v)` tuples in a single comprehension.
- **One sort** — edges are sorted by weight with Timsort; ties need no special handling because every minimum spanning tree has the same total weight.
- **Iterative union-find** — path halving plus union by size, with the find inlined in the main loop (no per-edge function calls), and an early exit once `n - 1` tree edges are taken.
- **Exact integers** — weights go up to 2^62 − 1 and totals past 2^63, so everything stays in Python's arbitrary-precision `int`; no floats anywhere.
- **Edge cases** — loops are ignored by the union-find (same root), repeated edges are handled naturally, a single vertex answers `0`, and a disconnected graph answers `-1` (including an isolated vertex with no edges).

## Interface

The program reads the graph from `/input/<id>.in` (the only file in `/input`) and writes its answer to `/output/<id>.out`:

```sh
python3 main.py
```

Input format: first line `n m`, then `m` lines of `u v w` (0-based vertices, `0 <= w < 2^62`). Output: one line, the MST total weight, or `-1` when the graph is not connected.

## Local results

All 7 public examples pass (answers 6, -1, 7, 0, 13844065254536904701, -1, and the 17,600-vertex practice test in ~0.16 s). A synthetic worst case (50,000 vertices, 100,000 edges) solves in ~0.28 s, inside the tightest 1.05 s cap.
