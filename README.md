# Proof of Rossi's EL-labelling conjecture for the permutohedron

**Authors:** Haobo Ma, Wenlin Zhang

We prove Rossi’s Conjecture 8.7 (arXiv:2611.25741v1, §8.4, p. 21) for every n ≥ 2 by labelling each adjacent block merge according to the cuts to its right. The edge from the empty face to a permutation carries its inversion number. Two labellings on the same alphabet from 0 through n(n−1)/2 give the same rising chain in every interval, one for strict increase and one for weak increase. With these bottom labels on four letters, restricting each merge label to depend on the two blocks alone raises the minimum alphabet size from seven to ten.

- PDF: [frozen public file](paper.pdf)
- DOI: [https://doi.org/10.5281/zenodo.25551934](https://doi.org/10.5281/zenodo.25551934)
- Concept DOI: [https://doi.org/10.5281/zenodo.25551933](https://doi.org/10.5281/zenodo.25551933)
- License: CC-BY-4.0
- Version: 2
- Mathesis record: [rossi-2026-el-labeling](https://mathesis-omega-research.apps.chrono-ai.fun/papers/rossi-2026-el-labeling?version=2)

## How to cite

Haobo Ma, Wenlin Zhang (2026). Proof of Rossi's EL-labelling conjecture for the permutohedron. Mathesis, version 2. https://doi.org/10.5281/zenodo.25551934

## Statement progress

| Statement | Formalization status | Source | Verification basis |
|---|---|---|---|
| Theorem (s1) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/900637a3c6df64cc46948bac782897f224ff656b/D5/S3/Combinatorics/Geometry/Permutohedra/RossiAllIntervals.lean) | No public receipt |
| Corollary (s2) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/900637a3c6df64cc46948bac782897f224ff656b/D5/S3/Combinatorics/Geometry/Permutohedra/RossiAllIntervals.lean) | No public receipt |
| Theorem (s3) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/900637a3c6df64cc46948bac782897f224ff656b/D5/S3/Combinatorics/Geometry/Permutohedra/RossiAllIntervals.lean) | No public receipt |
| Corollary (s4) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/900637a3c6df64cc46948bac782897f224ff656b/D5/S3/Combinatorics/Geometry/Permutohedra/RossiAllIntervals.lean) | No public receipt |

## Prove a result from this paper

For a ready paper-owned target, read its statement, mathematical value and source in `lean/targets.json`, then the exact proposition in `lean/targets/TARGET_ID/Target.lean`. In GitHub's browser editor, edit `lean/proofs/TARGET_ID/Solution.lean` and optional helpers under `lean/proofs/TARGET_ID/Modules/`, then open one target per pull request. Read the **Mathesis paper proof** check on that revision. This route needs no local Rust or Lean build, NyxID API token or shared-request registration. See [CONTRIBUTING.md](CONTRIBUTING.md) for the proof declaration, optional local setup and other contribution routes.

Mathesis aggregates paper targets and existing shared requests in one task pool and leaderboard, preserving original proof evidence and existing credit eligibility. Original paper authors and proof contributors remain separate; `formalization/nodes.json` retains the projected statement evidence and attribution. If this repository has no ready paper-owned target, follow the target's linked action in the Mathesis task pool.
