import click
from src.storage.index_store import list_index_filtered


@click.command()
@click.option("--risk")
@click.option("--type")
@click.option("--since")
@click.option("--limit", default=50)
def list_cmd(risk, type, since, limit):
    """List stored IOC intelligence records."""
    df = list_index_filtered(risk, type, since, limit)
    click.echo(df.to_string(index=False))
