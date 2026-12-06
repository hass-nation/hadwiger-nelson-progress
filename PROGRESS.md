# Progress

Status on 6 December 2026.

## Verification and census (December 2026)

**VERIFIED BY CODE:** The search store was consolidated into a census and the proof path was re-checked by independent tools.

- **Census snapshot:** 4,766 stored graph rows, of which 252 assert non-4-colourability. All 252 are distinct up to isomorphism (Weisfeiler–Lehman refinement plus exact VF2); no duplicate was found.
- **Proof ledger:** 56 canonical certificates are replay-verified, 5 are captured but not replayed, and 1 proof file is missing. The missing row is not counted as evidence.
- **Second checker:** a separate pure-Python RUP checker, which does not use drat-trim, replayed two complete 509-vertex proofs. It checked 86,478 and 112,010 additions respectively, reached the empty clause both times, and found no non-RUP step.
- **Encoder audit:** an independent re-derivation of the CNF from each graph's edge list matched the stored formula exactly (13,295 expected clauses plus 3 symmetry-anchor units; zero missing clauses). This closes the gap between “the DRAT proof verifies” and “the CNF encodes this graph”.
- **Criticality and closure:** the 509-vertex, 2,433-edge parts-509 graph `44886891…` is vertex-critical: all 509 one-vertex deletions have a checked 4-colouring. By the closure lemma every proper induced subgraph of it is 4-colourable, so no deletion-based operator can derive a smaller non-4-colourable graph from it. Forcing profiles agree: 509 / 509 vertices blocked, 0 free colours.
- **Deletion chain:** audits of the 520-, 521- and 523-vertex parents each found exactly one removable vertex; the resulting 519/520/522-vertex shrinks were themselves audited and are fully vertex-critical. Those chains terminate at 519, 520 and 522 vertices respectively; 519 is the smallest terminal graph.

### Limits

- Exact-coordinate provenance is not established for any of the 252 census graphs. The platform's reconstructor works in Q(√3, √11); the 2,433-edge graph is not representable in that ring at denominator ≤ 6. Exact certification needs the larger field used by the 2,241-edge candidate, Q(√3, √5, √11).
- The census is a snapshot of a live store, not a frozen release.

## Earlier campaign status (24 November 2026)

### Completed campaign

**VERIFIED BY CODE:** The forward search screened all scheduled work:

- Single points: 697 scheduled; all covered. The append-only output contains 700 records because some work was repeated during resumable execution.
- Adjacent pairs: 3,744 / 3,744 screened.
- Candidates below 2,242 edges: one.
- Best verified candidate: point 577, producing 2,241 edges.

The best single-point result removed five old edges and added four new ones. The best pair result reached 2,242 edges and did not improve the headline candidate.

### Engineering progress

- A shared SQLite work queue replaced fixed worker partitions.
- Previously completed JSONL records are pre-marked done when rebuilding the queue.
- Learned 4-colourings are shared across workers as CPU-checked SAT witnesses.
- A larger Kempe-derived starting pool and shared memory mapping reduced repeated work.
- Validation reproduced the earlier R0 and net values on 10 single points and three pairs.

### GPU experiments

**VERIFIED BY CODE:** GPU candidate generation produced four exact supergraphs after CPU/SymPy confirmation of every edge, but none demonstrated an improvement below 2,242 edges.

The experimental GPU colouring search failed sanity checks on deliberately easy 4-colourable graphs. Its earlier zero-success benchmark is therefore not trusted as evidence about GPU local search in general, and no GPU colouring code was adopted.
