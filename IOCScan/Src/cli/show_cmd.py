import click
from src.storage.index_store import find_latest, load_index
from src.storage.record_store import load_record
from src.renderers.output_router import render_output, OutputFormat
from src.errors.model import RecordReadError


@click.command()
@click.argument("ioc")
@click.option("--latest", is_flag=True)
@click.option("--at")
@click.option("--out", default="ascii")
def show(ioc, latest, at, out):
    """Display a previously saved IOC intelligence record."""
    if latest:
        entry = find_latest(ioc)
        if entry is None:
            click.echo(f"No records found for {ioc}")
            return
        path = entry["record_path"]
    elif at:
        df = load_index()
        subset = df[(df["ioc"] == ioc) & (df["timestamp"] == at)]
        if subset.empty:
            click.echo(f"No record for {ioc} at {at}")
            return
        path = subset.iloc[0]["record_path"]
    else:
        click.echo("Use --latest or --at")
        return

    try:
        record = load_record(path)
    except RecordReadError as e:
        click.echo(f"Error: {e}")
        return

    fmt = OutputFormat(out.lower())
    output = render_output(record, fmt)
    click.echo(output)
