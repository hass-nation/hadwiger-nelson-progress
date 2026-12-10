# Hadwiger–Nelson computational progress

This repository is a concise public record of computational work on finite unit-distance graphs related to the Hadwiger–Nelson problem. It contains results, current progress, and planned work only. It is not a full reproducibility archive.

## Current headline

**VERIFIED BY CODE:** A 509-vertex, 2,241-edge unit-distance graph has passed the project’s exact-geometry, DRAT, and proper five-colouring checks.

The construction starts from the 2,242-edge graph used by the current search, removes five edges, and adds one exact point with four incident unit edges. The resulting graph has 2,241 edges.

## What this does and does not establish

- **PROVEN by checked certificates:** the published candidate is not 4-colourable and has a proper 5-colouring.
- **VERIFIED BY CODE:** all its listed edges are exact unit distances and its 509 points are distinct.
- This is not a claim of global edge-minimality.
- This is not a minimum-order claim.
- This does not improve the known bounds for the chromatic number of the plane.
- Prior-art comparison is still in progress; no novelty or record claim is made here.

## December 2026 verification update

**VERIFIED BY CODE:** An independent RUP-only checker, separate from drat-trim, replayed two complete 509-vertex DRAT certificates (86,478 and 112,010 additions) to the empty clause without finding a non-RUP step. A separate audit re-derived both CNFs from the graph edge lists and found zero missing clauses.

**PROVEN (given checked colourings):** A separate 509-vertex, 2,433-edge parts-509 census graph is vertex-critical: all 509 one-vertex deletions are 4-colourable. Every proper induced subgraph is therefore 4-colourable, so deletion-based minimisation cannot produce a smaller non-4-colourable graph from it.

The 2,241-edge candidate below remains the project's edge-count headline; the 2,433-edge graph is a different census graph.

See [RESULTS.md](RESULTS.md), [PROGRESS.md](PROGRESS.md), and [PLANS.md](PLANS.md).

Last updated: 6 December 2026.

## Computational essay

A self-checking essay on the 5- and 7-color bounds is published at
<https://hass-nation.github.io/hadwiger-nelson-progress/>.

