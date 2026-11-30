# Functional and non-functional requirements

**Document owner** · Data analyst and data engineer  
**Status** · Fictional pilot example for team review  
**Related work** · [#7 Specify exception logic and operating targets](https://github.com/Huzefaaa2/inventory-reorder-project-example/issues/7) · [#10 Test the inclusive two-day inbound window](https://github.com/Huzefaaa2/inventory-reorder-project-example/issues/10) · [#11 Give buyers a ranked shortlist with an explanation](https://github.com/Huzefaaa2/inventory-reorder-project-example/issues/11) · [#12 Reconcile the shortlist against a buyer’s manual sample](https://github.com/Huzefaaa2/inventory-reorder-project-example/issues/12)

## Reusable template

**Record header** · Owner [role] · Reviewer [role] · Status [draft/reviewed/approved] · Review date [YYYY-MM-DD] · Story [URL]

| ID | Type | User or service requirement | Given / when / then | Evidence and owner |
| --- | --- | --- | --- | --- |
| [FR/NFR-01] | [functional, freshness, access, recovery, performance] | [testable requirement] | [input, action, expected result] | [test and reviewer] |

Specify how nulls, zeros, duplicates, late data, boundary dates and exclusions are tested. State the release-blocking conditions.

## Worked example · Inventory reorder pilot

| ID | Requirement | Test and expected outcome |
| --- | --- | --- |
| FR-01 | Only open inbound due from cutoff day through day +2 inclusive counts. | +2 qualifies. +3, overdue and closed lines do not. |
| FR-02 | Report a shortage only when available is below the reorder point. | 12 − 4 + 2 = 10 vs 15 gives gap 5. At 15 vs 15, absence from the shortlist is correct. |
| FR-03 | Rank gaps largest first, then SKU, and show freshness. | Positive ties have stable SKU order. Zero exceptions on a complete load shows a fresh empty list. |
| NFR-01 | Complete accepted snapshot by 07:30 UTC for a pilot day. | Check all three manifests and publish timestamp. A missed cutoff leaves previous snapshot marked stale. |
| NFR-02 | p95 report retrieval below 3 seconds over 20 representative queries. | Sort elapsed times. The nearest-rank 19th value must be below 3 seconds. Save test context and observations. |
| NFR-03 | Buyers can read approved fields and cannot modify the mart or raise a PO from the report. | Test with a buyer account and record the permissions check. |
| NFR-04 | A replay of the same cutoff produces the same results. | Compare row count, key set and gap values before and after replay. |

**Boundary fixtures** · A missing policy is a publication error. A present PO feed with no qualifying line contributes zero. Negative available stock remains a valid exception. For on hand 2, reserved 5 and no inbound, available is −3 and a threshold of 10 gives a gap of 13.

[Wiki home](https://github.com/Huzefaaa2/inventory-reorder-project-example/wiki) · [All project issues](https://github.com/Huzefaaa2/inventory-reorder-project-example/issues)
