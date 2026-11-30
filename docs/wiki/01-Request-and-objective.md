# Request and business objective

**Document owner** · Supply planning sponsor  
**Status** · Fictional pilot example for team review  
**Related work** · [#1 Give buyers a morning list of items to replenish](https://github.com/Huzefaaa2/inventory-reorder-project-example/issues/1) · [#2 Cut the morning replenishment review from 30 minutes to 10](https://github.com/Huzefaaa2/inventory-reorder-project-example/issues/2) · [#17 Measure the first ten buying reviews](https://github.com/Huzefaaa2/inventory-reorder-project-example/issues/17)

## Reusable template

**Record header** · Owner [role] · Reviewer [role] · Status [draft/reviewed/approved] · Review date [YYYY-MM-DD] · Story [URL]

| Requester and sponsor | Decision and user | Current process and baseline | Target, window and source | Accept, defer or decline |
| --- | --- | --- | --- | --- |
| [roles] | [who does what, by when] | [measure and source] | [metric, population, due date] | [decision, owner, next review] |

Record the cost of doing nothing, exception guardrail, dependencies and unanswered questions.

## Worked example · Inventory reorder pilot

| Request | Worked example |
| --- | --- |
| Requester / sponsor | Replenishment buyer / supply planning lead |
| Business decision | Choose which warehouse-SKU pairs need manual replenishment review before morning buying begins. |
| Current state | A buyer cross-checks the balance extract, reservations, open POs and a policy sheet. Illustrative median preparation time is 30 minutes. |
| Pilot objective | At most 10 minutes median across ten comparable mornings. Record start/end and interruptions. |
| Quality guardrail | Compare flagged and unflagged SKUs against the buyer’s sample. Log any missed shortage before expansion. |
| Decision | Begin a one-warehouse pilot. The closeout decision belongs to the sponsor after ten measured mornings. |

**Discovery question** · Does the buyer start the clock when the feeds arrive or when the review starts? For the pilot, use the first review action and stop when the shortlist is accepted. Log feed delays separately.

[Wiki home](https://github.com/Huzefaaa2/inventory-reorder-project-example/wiki) · [All project issues](https://github.com/Huzefaaa2/inventory-reorder-project-example/issues)
