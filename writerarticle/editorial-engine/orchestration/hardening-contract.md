# Deterministic hardening contract

This optional advanced workflow applies when traceable production states are useful; ordinary article writing and revision do not require it.

This skill separates **decision determinism** from **creative variation**. The objective is not byte-identical generation; it is stable decisions under the same validated evidence and controlled variation only where explicitly authorized.

## Authority order

1. Current user instruction and explicit approval.
2. Current first-party evidence or exact live platform/tool evidence.
3. Current authoritative external evidence permitted by the skill.
4. Validated project artifacts and approved handoffs.
5. Skill defaults and engine rules.
6. Persistent supplied project context, which is advisory for volatile facts until revalidated.

When two rules conflict, use `config/hardening.json` and this authority order; do not silently average contradictory instructions.

## State vector

Track domain state and sequential event-loop state separately. Use `config/hardening.json > state_projection` to validate compatible pairs. A domain gate cannot be bypassed merely because the loop state advanced.

## Decision fingerprints

For each material decision, persist four deterministic SHA-256 fingerprints when practical: `input_fingerprint`, `evidence_fingerprint`, `decision_fingerprint`, and `artifact_fingerprint`. UUIDs/timestamps remain audit identifiers and are intentionally non-deterministic; fingerprints are the replay identity.

## Variation contract

Before generative work, classify material fields as `LOCKED`, `CONTROLLED`, `FREE`, or `FORBIDDEN`. On correction, change only the failed `CONTROLLED` or `FREE` dimensions unless a new approval explicitly unlocks a `LOCKED` dimension.

## Factor routing

Hard gates are binary and must not be diluted into weighted scores. Preferences may be weighted only when the scale, weights and tie-breakers are declared before scoring. Near ties require a documented tie-breaker or sensitivity note rather than arbitrary selection.

## Continuous-delivery DAG

Every substantial delivery should declare upstream dependencies. A changed input invalidates only itself and downstream artifacts. Packaging is atomic: validate -> rebuild impacted nodes -> delivery validation -> manifest/checksums -> package -> deliver.

## Maintenance checks

Run `python scripts/prompt_lint.py` and `python scripts/run_hardening_regression.py` after any skill update. Hardening regressions protect invariants, not current external facts.
