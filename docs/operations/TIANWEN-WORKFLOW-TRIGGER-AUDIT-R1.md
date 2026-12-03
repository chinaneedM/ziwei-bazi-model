# Tianwen workflow trigger inventory R1 — 2026-12-03

Pinned formal admission 968a1c3d6c4b8a4f2b5f088ccc350db168594317, parent 8e55c9b3d0c21fbe59f326b2d04922d80c9cce14, tree a430be50fc1c77faa2c4512a66fd26454ef302ed. Staging full CI run47133517916 SUCCESS, 6299 tests; formal push currently triggers 283 advertised records including staging (pagination observed 281 unique, 154 formal success, 16 running, 110 queued, one staging success; transient snapshot, no complete acceptance). Formal branch 1639 sources / 316 shards, Matrix222/222, graph819/581, 60 OPEN five P0, core CLOSED. No authority changes.

## Evidence and classification

Pinned tree lists 1097 workflow blobs. Actual inspection:
- verify-batch-12hx-exact-head and 12gv: shared state trigger already present before sharding; inline assertions and commit-status write may not be replaced by ordinary main CI.
- verify-tianwen-13ga-nlc-original-d26-d28: branch-only push, no paths filter.
- 13fj, 13kx, 13ln: state + legacy ledger + storage binding and parts, explicit specialized validators and tests; main ci.yml ace74618a156db0f7f24af7e86ac5ed7bded93eb lacks literal invocations of several of them. Full unittest may exercise them, but literal absence/presence is not equivalence proof.
- verify-research-omission-continuity and main CI remain mandatory; no reduction in gates. Source-only admission changes shared state and storage but does not authorize omission of risk, genealogy or historical exact-head assertions.

## Isolated investigation

New script reads exact Git tree and fixed admission parent diff, parses workflow YAML using BaseLoader and conservative simple glob support, marks unsupported patterns/parse errors explicitly. Inventory per workflow includes exact blob, branch/path classification, literal script overlap with main CI, inline Python and commit-status API indicators. Runs only on dedicated staging branch, contents:read, no persisted credentials; output artifact short retention. No changes to any existing workflow trigger, no cancellation of pending formal jobs, no additional write permission. Static classification is not actual trigger replay, dependency closure, branch protection or proof of redundant tests. Compare result against final paginated actual runs, then plan narrowly scoped equivalence validation before proposing trigger changes. Main CI also runs on staging by existing unfiltered push contract, not disabled. New script requires actual CI result; this is an investigation, not achieved CI optimization. Historical replay patch 9a2d367685ac4db84a0ba537ed0e6bff47ca3bd0 remains separate.
