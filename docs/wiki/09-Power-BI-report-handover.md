Use this page to connect a business decision to an editable Power BI report and the numbers a reviewer should see.

## Reusable report record

| Field | Fill in for your project |
| --- | --- |
| Decision and audience | Who uses the report, when, and which decision follows? |
| Source and grain | What does one row represent? Which keys and dates control the report? |
| KPI and owner | Give the formula, units, filter behavior and the business reviewer. |
| Freshness | Give the cutoff, timestamp, and the expected display for a late or missing batch. |
| Acceptance | Record the filter, expected value, actual value, tester, and commit tested. |
| Delivery and support | Link the story, editable project, sample inputs, test queries and runbook. |

## Daily Net Sales

The sales manager uses the store comparison for the 08:00 UTC call. Finance owns the definition of net sales. For each published trading date and store, net is posted gross less positive refunds. The model divides integer cents by 100 for display.

| Check | Expected result |
| --- | --- |
| 2026-11-23, both stores | Gross 100.00, refunds 25.00, net 75.00 |
| Store A / Store B | A nets 80.00 after a corrected refund. B has only a refund and nets −5.00. |
| Late or missing feed | The late day shows the prior complete amount and timestamp. A day without a published batch shows blank amounts. |

[Report story](https://github.com/Huzefaaa2/data-delivery-project-template/issues/11) · [Editable project and setup](https://github.com/Huzefaaa2/data-delivery-project-template/tree/main/powerbi) · [Model and KPIs](https://github.com/Huzefaaa2/data-delivery-project-template/tree/main/docs/data-model) · [Acceptance checks](https://github.com/Huzefaaa2/data-delivery-project-template/tree/main/powerbi/tests) · [Support guide](https://github.com/Huzefaaa2/data-delivery-project-template/tree/main/docs/operations)

## Inventory Reorder

The buyer uses the ranked shortlist to review warehouse–SKU pairs below policy. Available stock is on hand minus reserved plus eligible open inbound due from the snapshot date through day +2 inclusive. The shortage equals the reorder point less available stock when that difference is positive.

| Check | Expected result |
| --- | --- |
| 2026-11-30, WH1 | Two of three items need review. C ranks first with a 13-unit gap, followed by A with a 5-unit gap. |
| SKU B | Available equals its point of 15. It counts as stocked and stays off the shortlist. |
| Healthy, stale or missing | A complete healthy day has zero exceptions. A stale day retains the previous snapshot. A missing batch has blank counts. |

[Report story](https://github.com/Huzefaaa2/inventory-reorder-project-example/issues/11) · [Editable project and setup](https://github.com/Huzefaaa2/inventory-reorder-project-example/tree/main/powerbi) · [Model and KPIs](https://github.com/Huzefaaa2/inventory-reorder-project-example/tree/main/docs/data-model) · [Acceptance checks](https://github.com/Huzefaaa2/inventory-reorder-project-example/tree/main/powerbi/tests) · [Support guide](https://github.com/Huzefaaa2/inventory-reorder-project-example/tree/main/docs/operations)
