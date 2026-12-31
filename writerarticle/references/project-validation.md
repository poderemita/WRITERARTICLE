# Optional project validation loop

Use the deterministic loop when selected for a full production package or when traceable correction states are useful. Ordinary research, small edits and analysis can use task-local evidence without scaffolding this loop. Domain-specific validators and prerequisites remain authoritative.

The operational path is INPUT → EVIDENCE → PLANNED → EXECUTING → VALIDATING → DELIVERY_VALIDATING → DELIVERED. Failed validation enters CORRECTING → REVALIDATING. Corrections require explicit revalidation, and delivery rejects open blocking corrections or a stale/non-PASS validation. The ledger documents this project; it is not a reusable memory or learning service.

Run scripts/event_loop.py <project> <command>; --help lists commands. CLI commands modify the specified project only. Run scripts/run_event_loop_regression.py to test illegal transitions, failed validation, correction/revalidation, blockers, iteration invalidation and tampering.

For ordinary file delivery use `scripts/validate_delivery.py <project> --require <formats>`. Existing loop state is always checked; `--advanced` also requires it when missing. `validate_project.py --advanced` requires scaffold state; its default validates existing state without requiring it.
