# Evidence review

For complex research keep EVIDENCE.json in the project using templates/evidence.json. A short edit needs no ledger. Give every material claim a stable ID, exact statement, type, source IDs, evidence status, limitations and review flag. Each source needs an ID, title, locator, publication date (null if unknown) and source type. Include page or section references in locators. Use VERIFIED for supported claims, PARTIALLY_VERIFIED for narrower evidence, CONFLICTING for unresolved disagreement, OUTDATED for stale evidence, UNVERIFIED for pending checks, UNSUPPORTED for missing support and NOT_AVAILABLE for inaccessible evidence.

Run scripts/validate_evidence.py EVIDENCE.json while drafting and add --release for final checks. Review the actual passages and their dates, populations, units, causal strength and limitations. Only mark a claim verified after reading its supporting evidence. Resolve flags or remove unsupported claims from final copy and the release ledger, retaining review history separately. Recheck every affected derivative after edits. A passing ledger checks internal consistency only.

Delivery and packaging enforce release checks whenever EVIDENCE.json exists at the project root or in a selected article folder. Keep drafts and historical records separate.
