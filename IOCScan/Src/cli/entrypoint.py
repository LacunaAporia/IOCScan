import click
from src.cli.scan_cmd import scan
from src.cli.show_cmd import show
from src.cli.list_cmd import list_cmd
from src.cli.batch_cmd import batch


@click.group()
def cli():
    """IOC Intelligence Scanner."""
    pass


cli.add_command(scan)
cli.add_command(show)
cli.add_command(list_cmd, name="list")
cli.add_command(batch)


def main():
    cli()
