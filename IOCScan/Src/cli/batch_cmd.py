import click
from src.orchestrator.scan_orchestrator import run_scan


@click.command()
@click.option("--file", required=True)
def batch(file):
    """Run batch scans from a file of IOCs."""
    with open(file) as f:
        iocs = [line.strip() for line in f if line.strip()]

    total = len(iocs)
    succeeded = 0
    failed = 0
    errors: list[str] = []

    for ioc in iocs:
        try:
            run_scan(ioc, None, notes="")
            succeeded += 1
        except Exception as e:
            failed += 1
            errors.append(f"{ioc}: {e}")

    click.echo(f"Total: {total}")
    click.echo(f"Succeeded: {succeeded}")
    click.echo(f"Failed: {failed}")

    if errors:
        click.echo("\nErrors:")
        for e in errors:
            click.echo(f"  - {e}")
