# Inventory Reorder report brief

**Audience** · Replenishment buyers deciding which items to investigate first.

**Decision** · Which warehouse items are short, what explains the gap, and is the source complete?

![Illustrated normal-day report preview](preview.svg)

| Page element | How to read it |
| --- | --- |
| Review day and warehouse | Choose a date first, then narrow the location. Clearing the day selects the latest review day. |
| Summary cards | Compare all stocked items with the count requiring review. |
| Detail table | Read the largest gap first. Use the row inputs to reconstruct the buyer’s calculation. |
| Publication record | Read the status as text, then compare review day, snapshot date and UTC publication time before acting. |

The preview illustrates the normal fixture. The editable report includes interactive slicers and the other review days. For a new project, replace the audience, decision, KPI owners and test cases, then attach a Desktop screenshot from UAT to the report story.

[Report story #11](https://github.com/Huzefaaa2/inventory-reorder-project-example/issues/11) · [Open the editable report](../../powerbi/README.md) · [KPI definitions](../data-model/README.md)
