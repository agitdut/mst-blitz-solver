#!/usr/bin/env python3
"""Local verification: run main.py against every public example from the kit
using the same file contract as grading (/input/<id>.in -> /output/<id>.out)
and diff each answer against the kit's reference output.

main.py hardcodes /input and /output for grading, so this driver imports it
as a module and overrides those two module constants per case.
"""
import importlib.util
import os
import shutil
import sys
import tempfile
import time

KIT = "/home/hatch/workspace/makefun/agent-key/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa-kit/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa-kit"
REPO = os.path.dirname(os.path.abspath(__file__))


def load_solver():
    spec = importlib.util.spec_from_file_location("mst_solver", os.path.join(REPO, "main.py"))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def main():
    solver = load_solver()
    cases = sorted(
        f for f in os.listdir(os.path.join(KIT, "examples", "input")) if f.endswith(".in")
    )
    failed = 0
    for name in cases:
        case_id = name[:-3]
        tmp = tempfile.mkdtemp()
        in_dir = os.path.join(tmp, "input")
        out_dir = os.path.join(tmp, "output")
        os.makedirs(in_dir)
        shutil.copy(os.path.join(KIT, "examples", "input", name), os.path.join(in_dir, name))
        solver.INPUT_DIR = in_dir
        solver.OUTPUT_DIR = out_dir
        t0 = time.perf_counter()
        solver.main()
        dt = time.perf_counter() - t0
        with open(os.path.join(out_dir, case_id + ".out")) as f:
            got = f.read().strip()
        with open(os.path.join(KIT, "examples", "reference", case_id + ".out")) as f:
            want = f.read().strip()
        status = "PASS" if got == want else "FAIL"
        if got != want:
            failed += 1
        print(f"{status} {case_id} ({dt*1000:.0f}ms) -> {got}")
        shutil.rmtree(tmp)
    print("ALL PASS" if failed == 0 else f"{failed} FAILURES")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
