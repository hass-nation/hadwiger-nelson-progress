# Results

All claims use the project labels **PROVEN**, **VERIFIED BY CODE**, or **HEURISTIC**.

| Graph | Vertices | Edges | Established property | Geometry SHA-256 |
|---|---:|---:|---|---|
| Exact Parts-509 rebuild | 509 | 2,442 | **PROVEN:** a checked DRAT certificate establishes non-4-colourability of a 2,441-edge spanning subgraph; exact unit-distance reconstruction verified | `a886678119f57281af8afe8429db1ab51221c63a758c377ef5b3fed383f0a273` |
| Census Parts-509 graph | 509 | 2,433 | **PROVEN:** non-4-colourable (canonical DRAT) and vertex-critical; **PROVEN (given checked colourings):** every proper induced subgraph is 4-colourable | `44886891b6bfc1ae0531fcdfc0b1985f813ee9b730018b8bfb041af29d7ad126` |
| Reduced Parts-509 graph | 509 | 2,294 | **PROVEN:** 5-chromatic and vertex-critical | `ba81e7dd3a9e1ecec6a1c49b7b723dddb2117f1b4afc65f5717759ba1f734bea` |
| Replacement graph | 509 | 2,259 | **PROVEN:** 5-chromatic and edge-critical; every single-edge deletion has a checked 4-colouring | `1f8510787243a8c4a7a26b1d6d010272c951cd444f6ac981a63fefecbf7496c2` |
| Current candidate | 509 | 2,241 | **PROVEN:** non-4-colourable by checked DRAT and has a checked proper 5-colouring; **VERIFIED BY CODE:** exact geometry | `7ce3d1022cd32b1e8246795494285479e41dc6096f2d5fef1d665aeb5ae406d4` |

## December 2026 verification addendum

### Census Parts-509 graph

`44886891b6bf…` is a 509-vertex, 2,433-edge parts-509 graph held in the search census. It is a different graph from the 2,241-edge candidate above; the 2,241 figure remains the project's edge-count headline.

- **PROVEN:** not 4-colourable, from the canonical k=4 DRAT certificate (CNF `56f54d67599872450e3860c80267da557261d5cd0542ab5e136e5c4f356162b4`, 2,036 variables, 13,298 clauses; DRAT `c8f453096f538720e5c8b50174659bde664ced6fc6e45aaaa19f5c6cc2bc77c0`).
- **VERIFIED BY CODE:** all 509 one-vertex deletions have a 4-colouring that was re-checked edge by edge in pure Python. The graph is vertex-critical.
- **PROVEN (given those colourings):** every proper induced subgraph is 4-colourable. A proper induced subgraph omits some vertex v, so it is a subgraph of G − v; restrict the 4-colouring of G − v. No deletion-based operator can produce a smaller non-4-colourable graph from this graph.
- **VERIFIED BY CODE:** forcing profiles: 509 / 509 vertices blocked, no free colour in any checked G − v colouring.

### Independent proof checks

- A separate pure-Python RUP checker (no drat-trim) replayed two complete 509-vertex certificates: 86,478 and 112,010 RUP additions, 54,046 and 67,795 deletions, empty clause reached in both; 69 s and 96 s.
- An independent encoder audit re-derived each CNF from the graph edge list and found zero missing clauses; the only extras were the three expected symmetry-anchor units.
- Store invariants: 8 / 8 pass, including canonical-certificate uniqueness, verified-implies-replayed, and on-disk hash agreement.

### Scope

The 2,433-edge graph is not claimed to be edge-critical, edge-minimal or minimum-order. The closure result is about proper induced subgraphs, not about supergraphs or non-deletion constructions.

## 2,241-edge verification record

- Removed edges: `(149,347)`, `(171,347)`, `(172,347)`, `(255,340)`, `(255,347)`.
- Added point neighbours: `3`, `14`, `70`, `172`.
- Edge arithmetic: `2242 - 5 + 4 = 2241`.
- Exact coordinate recovery used the field `Q(sqrt(3), sqrt(5), sqrt(11))`.
- Exact geometry checking found zero non-unit edges and zero coincident points.
- The proof report recorded `drat_trim_verified: true` and `five_colouring_proper: true`.
- An independent DRAT recheck returned `s VERIFIED`.
- An independent reload checked the five-colouring on all 2,241 edges.

Certificate hashes:

- Graph: `7ce3d1022cd32b1e8246795494285479e41dc6096f2d5fef1d665aeb5ae406d4`
- CNF: `f6c3e1651ffc196d21ae6c066ccd9e8a9a41ada359fc4977e2e0c894964bc43d`
- DRAT: `a28f3dd80d386783a0ac702136085a9984fd12e1eaf1ea59d7c0f13d1e799d2a`

## Scope of the 2,241-edge candidate

The 2,259-edge graph is edge-critical within its fixed edge set. No artifact currently establishes that the 2,241-edge graph is edge-critical, globally edge-minimal, or minimum-order. No novelty claim is made pending a careful prior-art comparison.
