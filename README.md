# Minimum Spanning Tree Blitz

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python 3.13](https://img.shields.io/badge/python-3.13-blue.svg)](https://www.python.org/downloads/release/python-3.13.0/)
[![makefun](https://img.shields.io/badge/makefun-bounty-green.svg)](https://make.fun/)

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