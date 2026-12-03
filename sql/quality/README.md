# Check missing reorder policies

[source_checks.sql](source_checks.sql) defines `source_violations`. Each row identifies a stock item that lacks a policy for the same date and warehouse. Check this view before using the report because an inner join would otherwise silently omit that item.

The supplied data gives zero violations. The runner also removes B’s policy in memory and checks that the missing-policy error is raised.

[Run the full example](../README.md)
