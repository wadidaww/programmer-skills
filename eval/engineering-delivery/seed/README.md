# Warehouse stock

Floor leads reconcile shelf counts on a shared machine. The existing Click command `python stock.py --db counts.db show` prints a JSON object mapping SKU to current stock. Other tools depend on it. Run on Python 3.9+ with Click 8.x.

The scanner produces UTF-8 CSV files with a header of `sku,quantity`. Product identifiers can contain punctuation, including commas. Each row supplies the final nonnegative whole-unit count for one SKU. A sheet with a repeated SKU or invalid row is sent back to the floor lead for correction. Rejected sheets must leave counts intact. An omitted SKU retains its existing count.

The supervisor handbook already documents the upcoming command as `python stock.py --db counts.db import SHEET.csv`. Operators need diagnostics that identify the offending row when correcting a bad record. They sometimes submit the same file again after losing the terminal output.
