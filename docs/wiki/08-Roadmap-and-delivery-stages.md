# Roadmap and delivery stages

**Owner** · Delivery lead. **Status** · Illustrative plan as of 30 November 2026. The sprint stages below show how to read a board in mid-delivery. For current status, use the [live GitHub roadmap](https://github.com/users/Huzefaaa2/projects/4/views/4).

## Reusable template

| Epic and issue | Accountable owner | Start | Target | Dependency / exit gate |
| --- | --- | --- | --- | --- |
| [capability, issue URL] | [role] | [YYYY-MM-DD] | [YYYY-MM-DD] | [predecessor and evidence] |

For each epic, enter **Start date** and **Target date** in the project's Team items table. On Roadmap, select those two date fields. List material dependencies and show overlapping dates only when downstream work can safely start on a partial deliverable. Keep business acceptance and release approval distinct.

## Worked example

| Epic | Dates in 2026 | Exit gate |
| --- | --- | --- |
| [Discovery and design](https://github.com/Huzefaaa2/inventory-reorder-project-example/issues/3) | 23 Nov–2 Dec | Buyer agrees scope, cutoff and shortage examples. |
| [Build and reconcile](https://github.com/Huzefaaa2/inventory-reorder-project-example/issues/8) | 30 Nov–11 Dec | Engineer passes contract checks and the analyst reconciles the shortlist. |
| [Release and support](https://github.com/Huzefaaa2/inventory-reorder-project-example/issues/13) | 10–24 Dec | Buyer accepts UAT, support rehearses recovery and the sponsor reviews pilot evidence. |

```mermaid
gantt
  title Inventory pilot delivery plan
  dateFormat YYYY-MM-DD
  axisFormat %d %b
  section Discovery
  Scope and design       :d, 2026-11-23, 2026-12-02
  section Delivery
  Build and reconcile    :b, 2026-11-30, 2026-12-11
  section Service
  Release and support    :r, 2026-12-10, 2026-12-24
```

| Board stage | Sample item | What the stage communicates |
| --- | --- | --- |
| Backlog | [Supplier lead-time request](https://github.com/Huzefaaa2/inventory-reorder-project-example/issues/16) | A buyer has requested the enhancement. The sponsor still needs to prioritise it. |
| Ready | [Design the source contracts](https://github.com/Huzefaaa2/inventory-reorder-project-example/issues/6) | The owner knows which schemas, source owners and failure rules to document. |
| In progress | [Build a replayable snapshot](https://github.com/Huzefaaa2/inventory-reorder-project-example/issues/9) | The engineer is implementing the broader pipeline. |
| In review | [Review the solution vision](https://github.com/Huzefaaa2/inventory-reorder-project-example/issues/5) | The design response is written and ready for stakeholder review. |
| Done | [Test the two-day inbound window](https://github.com/Huzefaaa2/inventory-reorder-project-example/issues/10) | The executable fixture passes the cutoff cases. The parent build story remains active. |

[Wiki home](https://github.com/Huzefaaa2/inventory-reorder-project-example/wiki) · [All work items](https://github.com/Huzefaaa2/inventory-reorder-project-example/issues)
