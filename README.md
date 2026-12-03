# Inventory reorder exceptions

[Download the GitHub Projects field guide for data teams (PDF)](./docs/GitHub_Projects_Field_Guide_for_Data_Teams.pdf?raw=true)

A buyer needs a morning list of warehouse items below their reorder point. Follow a five-unit shortage from source data to the analyst’s list, the release gate and the support runbook.

[Open the GitHub Project](https://github.com/users/Huzefaaa2/projects/4) · [Open the roadmap](https://github.com/users/Huzefaaa2/projects/4/views/4) · [Read the team playbook](docs/project-playbook.md) · [Open the reusable Wiki](https://github.com/Huzefaaa2/inventory-reorder-project-example/wiki)

[Explore the SQL walkthrough](sql/README.md) to trace eligible inbound orders into a ranked buyer shortlist and a warehouse summary. Each SQL folder has its own guide.

[Open the **Inventory Reorder Power BI example**](powerbi/README.md) to refresh the editable report with fictional CSVs, then [check the expected results](powerbi/tests/README.md).

## Follow one delivery thread

| Work item | What to look for |
| --- | --- |
| [#1 · Give buyers a morning list of items to replenish](https://github.com/Huzefaaa2/inventory-reorder-project-example/issues/1) | Intake · Replenishment buyer |
| [#2 · Cut the morning replenishment review from 30 minutes to 10](https://github.com/Huzefaaa2/inventory-reorder-project-example/issues/2) | Objective · Supply planning sponsor |
| [#3 · Agree the stock decision and design](https://github.com/Huzefaaa2/inventory-reorder-project-example/issues/3) | Epic · Analytics lead |
| [#4 · Gather buyer and warehouse requirements and scope](https://github.com/Huzefaaa2/inventory-reorder-project-example/issues/4) | Story · Data analyst |
| [#5 · Review the solution vision with five roles](https://github.com/Huzefaaa2/inventory-reorder-project-example/issues/5) | Story · Solution architect |
| [#6 · Design the warehouse-SKU snapshot and source contracts](https://github.com/Huzefaaa2/inventory-reorder-project-example/issues/6) | Story · Data engineer |
| [#7 · Specify exception logic and operating targets](https://github.com/Huzefaaa2/inventory-reorder-project-example/issues/7) | Story · Data analyst + data engineer |
| [#8 · Build the daily reorder list](https://github.com/Huzefaaa2/inventory-reorder-project-example/issues/8) | Epic · Engineering lead |
| [#9 · Build a replayable inventory and inbound snapshot](https://github.com/Huzefaaa2/inventory-reorder-project-example/issues/9) | Story · Data engineer |
| [#10 · Test the inclusive two-day inbound window](https://github.com/Huzefaaa2/inventory-reorder-project-example/issues/10) | Task · Data engineer |
| [#11 · Give buyers a ranked shortlist with an explanation](https://github.com/Huzefaaa2/inventory-reorder-project-example/issues/11) | Story · Data analyst |
| [#12 · Reconcile the shortlist against a buyer’s manual sample](https://github.com/Huzefaaa2/inventory-reorder-project-example/issues/12) | Task · Data analyst |
| [#13 · Release the pilot and support the buying desk](https://github.com/Huzefaaa2/inventory-reorder-project-example/issues/13) | Epic · Service owner |
| [#14 · Validate release, fallback and buyer handover](https://github.com/Huzefaaa2/inventory-reorder-project-example/issues/14) | Story · Buyer + release owner |
| [#15 · Rehearse recovery when purchasing misses its feed](https://github.com/Huzefaaa2/inventory-reorder-project-example/issues/15) | Task · Support engineer |
| [#16 · Add supplier lead time to reorder prioritisation](https://github.com/Huzefaaa2/inventory-reorder-project-example/issues/16) | Feature request · Buyer lead |
| [#17 · Measure the first ten buying reviews](https://github.com/Huzefaaa2/inventory-reorder-project-example/issues/17) | Task · Data analyst + sponsor |

## Try the acceptance test

Run `python3 examples/check_fixture.py` locally. It uses in-memory SQLite and Python’s standard library. Expected shortages are SKU C (13 units) and SKU A (5 units). SKU B equals its reorder point and is excluded. All business data, schedules and sign-offs described as samples are fictional. A completed training task can demonstrate a test without claiming a production release.

## Reuse the documentation

Each design or delivery story links to a Wiki page containing a blank record and a worked example. Copy the blank record into a new page, replace the assumptions, and link it to the new story. The [source Markdown](docs/wiki) is also versioned here. The public Wiki and issues are available to readers; board access is managed separately.
