-- ISO dates use YYYY-MM-DD. Each item uses a single stocking unit.
CREATE TABLE stock (
    as_of TEXT NOT NULL,
    warehouse_id TEXT NOT NULL,
    sku TEXT NOT NULL,
    on_hand INTEGER NOT NULL,
    reserved INTEGER NOT NULL,
    PRIMARY KEY (as_of, warehouse_id, sku)
);

CREATE TABLE policy (
    as_of TEXT NOT NULL,
    warehouse_id TEXT NOT NULL,
    sku TEXT NOT NULL,
    reorder_point INTEGER NOT NULL,
    PRIMARY KEY (as_of, warehouse_id, sku)
);

CREATE TABLE po_lines (
    as_of TEXT NOT NULL,
    po_line_id TEXT NOT NULL,
    warehouse_id TEXT NOT NULL,
    sku TEXT NOT NULL,
    status TEXT NOT NULL,
    due_date TEXT NOT NULL,
    remaining_qty INTEGER NOT NULL,
    PRIMARY KEY (as_of, po_line_id)
);
