import click
from src.orchestrator.scan_orchestrator import run_scan
from src.renderers.output_router import render_output, OutputFormat


@click.command()
@click.option("--ip")
@click.option("--domain")
@click.option("--url")
@click.option("--sources", default="")
@click.option("--out", default="ascii")
@click.option("--save", is_flag=True)
@click.option("--notes", default="")
def scan(ip, domain, url, sources, out, save, notes):
    """Run a new scan on an IOC."""
    ioc = ip or domain or url
    source_list = sources.split(",") if sources else None

    record = run_scan(ioc, source_list, notes)
    fmt = OutputFormat(out.lower())
    output = render_output(record, fmt)

    if isinstance(output, str):
        click.echo(output)
    else:
        filename = f"{ioc.replace('/', '_')}.pdf"
        with open(filename, "wb") as f:
            f.write(output)
        click.echo(f"PDF written to {filename}")
