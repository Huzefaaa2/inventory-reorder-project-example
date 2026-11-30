# Operations, benefits and change intake

**Document owner** · Service owner  
**Status** · Fictional pilot example for team review  
**Related work** · [#13 Release the pilot and support the buying desk](https://github.com/Huzefaaa2/inventory-reorder-project-example/issues/13) · [#15 Rehearse recovery when purchasing misses its feed](https://github.com/Huzefaaa2/inventory-reorder-project-example/issues/15) · [#16 Add supplier lead time to reorder prioritisation](https://github.com/Huzefaaa2/inventory-reorder-project-example/issues/16) · [#17 Measure the first ten buying reviews](https://github.com/Huzefaaa2/inventory-reorder-project-example/issues/17)

## Reusable template

**Record header** · Owner [role] · Reviewer [role] · Status [draft/reviewed/approved] · Review date [YYYY-MM-DD] · Story [URL]

| Trigger or alert | Impact and owner | Diagnose | Recover and verify | Close and learn |
| --- | --- | --- | --- | --- |
| [condition, time, severity] | [affected users/data, role] | [first three checks] | [replay, reconcile, promote] | [timestamps, prevention owner] |

**Value review** · Baseline [measure]. Window [sample]. Target [value]. Observed [value]. Decision [expand/change/stop]. **Change intake** · Requester, decision enabled, scope impact, priority, owner and next review.

## Worked example · Inventory reorder pilot

| Step | Purchasing feed missing at 07:30 UTC |
| --- | --- |
| Detect and contain | Record the affected cutoff and warehouse. Stop promotion. Keep the last complete snapshot visible with its age. |
| Triage | Support checks arrival manifests, record counts and batch IDs. Verify inventory and policy separately. Escalate the missing PO file to the purchasing owner. |
| Recover | Replay the same cutoff from retained inputs. Validate uniqueness, recompute eligible inbound and reconcile the control gap of 5. |
| Communicate and close | Tell the buyer the affected date and when freshness is restored. Record detection, restoration, owner, business impact and follow-up. |
| Review benefits | Analyst times ten mornings and records the median plus buyer-confirmed misses. Sponsor records expand/change/stop. Actual production measurements remain open. |
| Intake a change | Supplier lead time may reorder the shortlist. Log the revised decision and missing-supplier fallback, estimate effort, then accept/defer/decline. |

**Example incident entry** · A simulated missing PO manifest holds WH1’s daily publication. The previous date remains visible. Close the rehearsal only after all three source manifests, the five-unit control and buyer-visible timestamp match. Add any prevention work as a linked issue.

[Wiki home](https://github.com/Huzefaaa2/inventory-reorder-project-example/wiki) · [All project issues](https://github.com/Huzefaaa2/inventory-reorder-project-example/issues)
