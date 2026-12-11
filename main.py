# Minimum Spanning Tree Blitz — fast Kruskal solver (Python 3.13, stdlib only).
#
# Grading contract (see the competition rules): for each test the program reads
# the graph from /input/<id>.in — the only file in /input — and writes one line,
# the exact MST total weight (or -1 when disconnected), to /output/<id>.out.
# Standard input is closed and standard output is not read, so this program
# never touches either channel for its answer.
#
# Speed matters as much as correctness here: the hidden tests allow only
# 1.05–1.28 s of wall time each, Python's start included, for up to 50,000
# vertices and 100,000 edges. So the whole solver is built around C-speed
# primitives: one bulk read, one C-level split, one C-level int conversion,
# C-level slicing to regroup the numbers, and a single Timsort of the edges.
# The union-find loop is the only Python-level loop over the edges, with
# path halving inlined and union by size, and it stops the moment the tree
# is complete. Weights reach 2**62 - 1 and totals pass 2**63, so every
# weight stays an exact Python int — no floats anywhere.
import os


def solve() -> None:
    # Find the single test file. (Not a fixed name: the id varies per test.)
    names = [name for name in os.listdir("/input") if name.endswith(".in")]
    in_path = "/input/" + names[0]
    case_id = names[0][:-3]

    with open(in_path, "rb") as f:
        raw = f.read()
    # One C-level pass turns the whole file into ints: n, m, then (u, v, w)
    # triples. Slicing regroups them without a Python-level loop.
    nums = list(map(int, raw.split()))
    n = nums[0]
    m = nums[1]

    if n == 1:
        answer = 0
    elif m == 0:
        answer = -1
    else:
        # Edges as (weight, u, v) so one sort orders them by weight.
        edges = sorted(zip(nums[4::3], nums[2::3], nums[3::3]))

        parent = list(range(n))
        size = [1] * n
        total = 0
        taken = 0
        need = n - 1
        for w, u, v in edges:
            if u == v:
                continue  # a loop can never join a spanning tree
            # Find u, with path halving.
            root_u = u
            while parent[root_u] != root_u:
                parent[root_u] = parent[parent[root_u]]
                root_u = parent[root_u]
            # Find v, with path halving.
            root_v = v
            while parent[root_v] != root_v:
                parent[root_v] = parent[parent[root_v]]
                root_v = parent[root_v]
            if root_u != root_v:
                # Union by size: attach the smaller tree under the larger.
                if size[root_u] < size[root_v]:
                    root_u, root_v = root_v, root_u
                parent[root_v] = root_u
                size[root_u] += size[root_v]
                total += w
                taken += 1
                if taken == need:
                    break
        answer = total if taken == need else -1

    os.makedirs("/output", exist_ok=True)
    with open("/output/" + case_id + ".out", "w") as f:
        f.write(str(answer) + "\n")


if __name__ == "__main__":
    solve()
