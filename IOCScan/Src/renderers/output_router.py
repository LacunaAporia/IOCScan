from enum import Enum
import json
from dataclasses import asdict
from src.models.intel_record import IntelRecord
from src.renderers.ascii_renderer import render_ascii
from src.renderers.pdf_renderer import render_pdf


class OutputFormat(str, Enum):
    ASCII = "ascii"
    PDF = "pdf"
    JSON = "json"


def record_to_json(record: IntelRecord) -> dict:
    return asdict(record)


def render_output(record: IntelRecord, fmt: OutputFormat) -> str | bytes:
    if fmt is OutputFormat.ASCII:
        return render_ascii(record)
    if fmt is OutputFormat.PDF:
        return render_pdf(record)
    if fmt is OutputFormat.JSON:
        return json.dumps(record_to_json(record), indent=2, default=str)
    raise ValueError(f"Unsupported output format: {fmt}")
