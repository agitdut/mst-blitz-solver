"""Minimum Spanning Tree Blitz: exact MST total weight, fast Kruskal.

Reads one graph from /input/<id>.in (the only file in /input) and writes
the total weight of its minimum spanning tree to /output/<id>.out,
or -1 when the graph is not connected. A single vertex answers 0.

Input format: first line n m; then m lines, each u v w (0-based endpoints,
0 <= w < 2**62). Loops and repeated edges are legal; equal weights are
common. The answer can exceed 2**63, so all arithmetic is exact Python int
(never float).

Speed: one pass over the bytes with map(int, data.split()), built-in
Timsort on (weight, u, v) triples, and an iterative union-find with path
halving + union by size, all inlined in the main loop. No imports beyond
the standard library; no stdout use (grading closes stdin and ignores
stdout).
"""

import os

INPUT_DIR = "/input"
OUTPUT_DIR = "/output"


def main():
    names = os.listdir(INPUT_DIR)
    in_name = names[0]
    in_path = os.path.join(INPUT_DIR, in_name)
    case_id = in_name[:-3] if in_name.endswith(".in") else in_name

    with open(in_path, "rb") as f:
        data = f.read()

    nums = list(map(int, data.split()))
    n = nums[0]
    m = nums[1] if len(nums) > 1 else 0

    parent = list(range(n))
    size = [1] * n

    total = 0
    taken = 0
    need = n - 1

    if need > 0 and m > 0:
        if m < need:
            # Fewer edges than n - 1: the graph cannot be connected.
            answer = -1
            os.makedirs(OUTPUT_DIR, exist_ok=True)
            with open(os.path.join(OUTPUT_DIR, case_id + ".out"), "w") as f:
                f.write(str(answer) + "\n")
            return

        it = iter(nums)
        next(it)
        next(it)
        # Triples (u, v, w) in file order, reordered to (w, u, v) for sort.
        edges = [(w, u, v) for u, v, w in zip(it, it, it)]
        edges.sort()

        for w, u, v in edges:
            if u == v:
                continue  # loop: never part of a spanning tree
            ru = u
            while parent[ru] != ru:
                parent[ru] = parent[parent[ru]]
                ru = parent[ru]
            rv = v
            while parent[rv] != rv:
                parent[rv] = parent[parent[rv]]
                rv = parent[rv]
            if ru != rv:
                if size[ru] < size[rv]:
                    ru, rv = rv, ru
                parent[rv] = ru
                size[ru] += size[rv]
                total += w
                taken += 1
                if taken == need:
                    break

    answer = total if taken == need else -1

    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(os.path.join(OUTPUT_DIR, case_id + ".out"), "w") as f:
        f.write(str(answer) + "\n")


if __name__ == "__main__":
    main()
