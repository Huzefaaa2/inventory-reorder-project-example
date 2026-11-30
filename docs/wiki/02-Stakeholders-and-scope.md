# Stakeholders, discovery and scope

**Document owner** · Data analyst  
**Status** · Fictional pilot example for team review  
**Related work** · [#3 Agree the stock decision and design](https://github.com/Huzefaaa2/inventory-reorder-project-example/issues/3) · [#4 Gather buyer and warehouse requirements and scope](https://github.com/Huzefaaa2/inventory-reorder-project-example/issues/4)

## Reusable template

**Record header** · Owner [role] · Reviewer [role] · Status [draft/reviewed/approved] · Review date [YYYY-MM-DD] · Story [URL]

| Role | Decision or input | Discovery question | Evidence | Sign-off owner |
| --- | --- | --- | --- | --- |
| [role] | [decision] | [question] | [interview, file or sample] | [role/date] |

| In scope | Out of scope | Assumption to validate | Change route |
| --- | --- | --- | --- |
| [people, products, dates] | [explicit exclusions] | [owner and due date] | [feature request] |

## Worked example · Inventory reorder pilot

| Role | Need or decision | Discovery finding | Evidence |
| --- | --- | --- | --- |
| Buyer | Which SKU needs a call? | Order by gap, then SKU. Keep the inputs visible. | Review a five-unit shortage together. |
| Warehouse owner | Is stock comparable? | On-hand and reserved use the same snapshot and unit. | Identify the cutoff and natural key. |
| Purchasing owner | Which inbound is credible? | Only open lines due today through day +2 count. | Walk one open, one closed and one overdue line. |
| Analyst / engineer | Which rows may be joined? | Aggregate PO lines before joining the snapshot. | Trace two lines for one SKU. |
| Support / sponsor | Can the buyer trust the list? | Hold publication on an incomplete source. Sponsor decides on expansion. | Rehearse a missing PO feed. |

**In scope** · One warehouse, active stocked SKUs, one unit per SKU, daily advice. **Out of scope** · Purchase order creation, supplier optimisation, inter-warehouse transfers and forecasting. An additional warehouse needs a fresh scope decision.

```mermaid
flowchart TD
  B["Buyer describes a shortage"] --> A["Analyst proposes the rule"]
  W["Warehouse owner confirms units"] --> A
  P["Purchasing confirms PO eligibility"] --> A
  A --> E["Engineer tests source joins"]
  E --> U["Buyer accepts worked cases"]
  U --> S["Support rehearses recovery"]
```

[Wiki home](https://github.com/Huzefaaa2/inventory-reorder-project-example/wiki) · [All project issues](https://github.com/Huzefaaa2/inventory-reorder-project-example/issues)
