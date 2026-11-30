# Solution vision and architecture decision

**Document owner** · Solution architect  
**Status** · Fictional pilot example for team review  
**Related work** · [#3 Agree the stock decision and design](https://github.com/Huzefaaa2/inventory-reorder-project-example/issues/3) · [#5 Review the solution vision with five roles](https://github.com/Huzefaaa2/inventory-reorder-project-example/issues/5)

## Reusable template

**Record header** · Owner [role] · Reviewer [role] · Status [draft/reviewed/approved] · Review date [YYYY-MM-DD] · Story [URL]

| Perspective | User need | Design implication | Acceptance evidence |
| --- | --- | --- | --- |
| Business / analytics / engineering / governance / operations | [decision or risk] | [design choice] | [proof] |

**Architecture decision record** · Context [problem]. Options [A and B]. Decision [choice and owner]. Consequence [tradeoff]. Revisit if [trigger]. Draw sources, transformations, consumers and the failure path.

## Worked example · Inventory reorder pilot

| Perspective | Design response | How the team checks it |
| --- | --- | --- |
| Business | Buyer reviews gaps without automatically ordering. | Buyer explains why SKU A appears. |
| Analytics | One published measure and deterministic sort order. | Recompute the gap from the displayed inputs. |
| Engineering | Capture feeds at a common cutoff, aggregate open inbound first and replace the daily partition on replay. | Replay one cutoff and compare row count and totals. |
| Governance | Expose read-only SKU/warehouse quantities to buyers. Exclude supplier contacts and customer data. | Inspect published columns and test the buyer role. |
| Operations | Publish only after all inputs and control totals pass. | Delay purchasing and observe the stale banner. |

**ADR-01 · Daily snapshot**. Direct live joins give newer values, but a buyer could see PO and inventory values from different times. Use the daily snapshot so a decision can be reproduced. Accept intraday staleness. Revisit if buyers need more than one ordering window per day.

```mermaid
flowchart TD
  I["Warehouse snapshot"] --> V["Validate inputs at one cutoff"]
  P["Purchase order lines"] --> V
  R["Reorder policy"] --> V
  V --> C{"All checks pass?"}
  C -->|Yes| M["Publish daily shortage mart"]
  C -->|No| H["Hold prior snapshot and flag stale"]
  M --> B["Buyer reviews exception list"]
  H --> B
```

[Wiki home](https://github.com/Huzefaaa2/inventory-reorder-project-example/wiki) · [All project issues](https://github.com/Huzefaaa2/inventory-reorder-project-example/issues)
