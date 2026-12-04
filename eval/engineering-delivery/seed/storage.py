"""Database access shared by warehouse tools."""
import sqlite3
from contextlib import contextmanager


@contextmanager
def connect(db):
    conn = sqlite3.connect(db)
    try:
        with conn:
            conn.execute(
                "CREATE TABLE IF NOT EXISTS stock "
                "(sku TEXT PRIMARY KEY, quantity INTEGER NOT NULL CHECK (quantity >= 0))"
            )
            yield conn
    finally:
        conn.close()


def set_quantity(conn, sku, quantity):
    conn.execute(
        "INSERT INTO stock (sku, quantity) VALUES (?, ?) "
        "ON CONFLICT(sku) DO UPDATE SET quantity = excluded.quantity",
        (sku, quantity),
    )
