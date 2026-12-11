# MST Blitz Solver

[![make.fun bounty](https://img.shields.io/badge/make.fun-bounty-blue)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)

Fast, exact minimum spanning tree solver for make.fun's
**"Minimum Spanning Tree Blitz: Fastest Solver Wins"** bounty ($2 in USDC).

Reads one undirected weighted graph and writes the total weight of its
minimum spanning tree — or `-1` when the graph is not connected. All
arithmetic is exact Python `int`, so weights up to 2^62 − 1 and totals past
2^63 stay exact; no floats anywhere.

## How it works

Kruskal's algorithm with an iterative union-find (path halving + union by
size). Edges are packed into single integers (`w << 32 | u << 16 | v`) so
sorting orders by weight using fast plain-int comparison, and the loop
unpacks them with two shifts. Loops are dropped at parse time; the scan
stops as soon as `n − 1` tree edges are taken.

## Run

```sh
python3 main.py
```

The program reads the single input file from `/input/<id>.in` (found via
`os.listdir`, honoring `MAKEFUN_INPUT_DIR` when set) and writes the answer
to `/output/<id>.out` (honoring `MAKEFUN_OUTPUT_DIR` when set). It reads no
standard input and prints no answer to standard output.

Input format: first line `n m` (vertices, edges), then `m` lines `u v w`
(0-based endpoints, integer weight). Output: one line with the exact MST
total weight, or `-1` if the graph is disconnected (`n = 1` gives `0`).

## Performance

Practice test (17,600 vertices, 50,600 edges): ~0.11 s solve time locally,
far under the 1.5 s cap. A synthetic worst case (50,000 vertices, 100,000
edges) solves in ~0.20 s. Local `grade-local` (process driver): 7/7 cases,
100/100 points.
