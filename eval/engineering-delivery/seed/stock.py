"""Inventory reconciliation CLI used by floor leads."""
import json
from pathlib import Path

import click

from storage import connect


@click.group()
@click.option("--db", type=click.Path(path_type=Path), required=True)
@click.pass_context
def cli(ctx, db):
    """Manage warehouse stock."""
    ctx.obj = db


@cli.command()
@click.pass_obj
def show(db):
    """Print a snapshot of all inventory."""
    with connect(db) as conn:
        rows = conn.execute("SELECT sku, quantity FROM stock ORDER BY sku")
        click.echo(json.dumps(dict(rows)))


if __name__ == "__main__":
    cli()
