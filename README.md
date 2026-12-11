# Minimum Spanning Tree Blitz

[![make.fun · u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![rank](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/agitdut/mst-blitz-solver/rank.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![reward](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/agitdut/mst-blitz-solver/reward.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)

Exact, fast MST solver for the [Minimum Spanning Tree Blitz](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa) bounty on make.fun. Reads one weighted undirected graph from `/input/<id>.in` and writes the total weight of its minimum spanning tree to `/output/<id>.out` — or `-1` when the graph is not connected (a single vertex answers `0`).

## Algorithm

Kruskal with exact integer arithmetic (weights up to 2^62 − 1, answers past 2^63 — never float):

- One-pass parse with `map(int, data.split())`.
- Built-in Timsort on `(weight, u, v)` triples.
- Iterative union-find with path halving and union by size, inlined in the main loop.
- Loops skipped; repeated edges and equal weights handled naturally.
- Early exit when `m < n - 1` (graph cannot be connected).

Standard library only, Python 3.13, deterministic — two runs produce byte-identical output.

## Usage

```bash
python3 main.py   # reads /input/<id>.in, writes /output/<id>.out
```

## Verify

```bash
python3 verify.py   # runs all 7 public examples + practice test, diffs vs kit reference
```