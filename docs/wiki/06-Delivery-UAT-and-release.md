# Delivery, UAT and release

**Document owner** · Release owner  
**Status** · Fictional pilot example for team review  
**Related work** · [#8 Build the daily reorder list](https://github.com/Huzefaaa2/inventory-reorder-project-example/issues/8) · [#12 Reconcile the shortlist against a buyer’s manual sample](https://github.com/Huzefaaa2/inventory-reorder-project-example/issues/12) · [#13 Release the pilot and support the buying desk](https://github.com/Huzefaaa2/inventory-reorder-project-example/issues/13) · [#14 Validate release, fallback and buyer handover](https://github.com/Huzefaaa2/inventory-reorder-project-example/issues/14)

## Reusable template

**Record header** · Owner [role] · Reviewer [role] · Status [draft/reviewed/approved] · Review date [YYYY-MM-DD] · Story [URL]

| Gate | Evidence and linked issue or PR | Reviewer | Decision / date |
| --- | --- | --- | --- |
| [contract, build, UAT, release] | [test output or change] | [role] | [pending, accept or reject] |

**Release record** · Version [tag]. Cutoff [time zone]. Deploy [steps]. Smoke test [expected output]. Rollback trigger [condition]. Restore [version/snapshot]. Verify [checks]. Inform [audience].

## Worked example · Inventory reorder pilot

| Gate | Worked evidence | Reviewer | Scenario position |
| --- | --- | --- | --- |
| Discovery | Scope and interview findings in the discovery page | Buyer and analyst | Example discovery record complete |
| Build | Five-unit control, equality and cutoff tests | Engineer | Inspect sample output and repeat with a corrected input |
| UAT | Buyer compares report against a hand-calculated positive, equality and no-inbound case | Buyer | Planned release gate |
| Release | Versioned snapshot, prior snapshot pointer, runbook and named on-call role | Service owner | Await UAT and rehearsal |

**UAT worksheet**

| Case | Expected result | Actual / evidence | Disposition |
| --- | --- | --- | --- |
| A · normal shortage | WH1, SKU A, available 10, gap 5 | [record observed row] | Pending buyer review |
| B · equality | Available equals threshold; excluded | [record result] | Pending buyer review |
| C · missing PO file | Retain previous date with visible stale warning | [record result] | Pending operations rehearsal |

**Cutover** · Tag candidate; stage all three feeds; reconcile counts and control SKU; approve; switch the report to the accepted snapshot; smoke-test as a buyer. Roll back on an incorrect gap or missing feed: restore the previous pointer, flag its age and revalidate the control before republishing.

```mermaid
flowchart TD
  T["Candidate snapshot"] --> Q{"Contract and controls pass?"}
  Q -->|No| F["Retain prior accepted snapshot"]
  Q -->|Yes| U{"Buyer accepts UAT?"}
  U -->|No| F
  U -->|Yes| R["Release and smoke-test"]
  R --> M["Monitor buying window"]
```

[Wiki home](https://github.com/Huzefaaa2/inventory-reorder-project-example/wiki) · [All project issues](https://github.com/Huzefaaa2/inventory-reorder-project-example/issues)
