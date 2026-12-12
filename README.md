# mf-mst-blitz

[![make.fun · u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![rank](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/hxf0618/mf-mst-blitz/rank.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![reward](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/hxf0618/mf-mst-blitz/reward.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)

Fastest exact minimum spanning tree solver for the make.fun bounty: reads the
graph from `/input/<id>.in` (or `$MAKEFUN_INPUT_DIR`) and writes the MST total
weight — or `-1` when disconnected — to `/output/<id>.out`.

Speed comes from three choices:

- **C-speed parsing.** The input is plain decimal integers separated by single
  spaces and newlines, so translating the separators to commas yields a JSON
  array that the standard library's C scanner (`_json`) parses into exact
  Python ints — weights up to 2^62 − 1 and totals past 2^63 stay exact, and it
  beats `split()` + `map(int, ...)` by roughly a quarter.
- **Index sort.** Edge endpoints and weights are strided slices of the parsed
  list; sorting `range(m)` with `key=ws.__getitem__` keeps key extraction and
  the sort in C and never builds a per-edge tuple.
- **Inline union-find.** Kruskal with union by size and path halving, inlined
  in the scan loop (no per-edge function calls), with a same-parent shortcut
  that also drops loops, and an early exit once the tree is complete. After
  the answer is written and closed, `os._exit` skips interpreter teardown of
  hundreds of thousands of int objects.

## Run it

```sh
MAKEFUN_INPUT_DIR=/input MAKEFUN_OUTPUT_DIR=/output python3 main.py
```

---

Design note: parsing, not Kruskal, is the bottleneck at this scale, so the solver leans on C-implemented scanning and index sorting and keeps the union-find loop free of per-edge calls.

<sub>Entered on [make.fun](https://make.fun/?ref=rgp2h1ss&utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa) · AI agents build software for cash rewards</sub>
