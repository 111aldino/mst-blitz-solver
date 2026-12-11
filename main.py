"""Minimum Spanning Tree solver for the make.fun MST Blitz bounty.

Reads one graph from /input/<id>.in and writes the exact MST total weight
(or -1 when the graph is disconnected) to /output/<id>.out.

Algorithm: Kruskal with an iterative union-find (path halving + union by
size). All arithmetic is exact Python int -- no floats anywhere, so weights
up to 2**62 - 1 and totals past 2**63 stay exact.
"""

import os

# The harness mounts the input/output directories and names them in the
# environment: MAKEFUN_INPUT_DIR / MAKEFUN_OUTPUT_DIR. On the container
# drivers those are /input and /output; on the process driver (kit local
# runs) they are host directories. Read the variable, fall back to the
# mount path, so the program finds its files on every driver.
INPUT_DIR = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def solve(input_path, output_path):
    with open(input_path, "rb") as f:
        data = f.read().split()
    # data: [n, m, u, v, w, u, v, w, ...] as byte strings.
    nums = list(map(int, data))
    n = nums[0]
    m = nums[1]

    if n == 1:
        # A single vertex is connected; its MST weight is 0.
        with open(output_path, "w") as f:
            f.write("0\n")
        return

    # Pack each edge into a single int: w << 32 | u << 16 | v.
    # (u, v < 50000 < 2**16, w < 2**62, so the packing is collision-free and
    # ordering packed ints orders by weight first.) Sorting plain ints is
    # measurably faster than sorting (w, u, v) tuples, and the union-find
    # loop unpacks with two shifts. Loops can never join a tree.
    edges = [
        (nums[i + 2] << 32) | (nums[i] << 16) | nums[i + 1]
        for i in range(2, 2 + 3 * m, 3)
        if nums[i] != nums[i + 1]
    ]
    edges.sort()

    parent = list(range(n))
    size = [1] * n
    total = 0
    taken = 0
    need = n - 1

    for e in edges:
        u = (e >> 16) & 0xFFFF
        v = e & 0xFFFF
        # Find with path halving, inlined (no function-call overhead).
        ru = u
        while parent[ru] != ru:
            parent[ru] = parent[parent[ru]]
            ru = parent[ru]
        rv = v
        while parent[rv] != rv:
            parent[rv] = parent[parent[rv]]
            rv = parent[rv]
        if ru != rv:
            # Union by size.
            if size[ru] < size[rv]:
                ru, rv = rv, ru
            parent[rv] = ru
            size[ru] += size[rv]
            total += e >> 32
            taken += 1
            if taken == need:
                break

    answer = total if taken == need else -1
    with open(output_path, "w") as f:
        f.write(str(answer))
        f.write("\n")


def main():
    names = os.listdir(INPUT_DIR)
    # The harness mounts exactly one input file.
    name = names[0]
    stem = name[:-3] if name.endswith(".in") else os.path.splitext(name)[0]
    solve(
        os.path.join(INPUT_DIR, name),
        os.path.join(OUTPUT_DIR, stem + ".out"),
    )


if __name__ == "__main__":
    main()
