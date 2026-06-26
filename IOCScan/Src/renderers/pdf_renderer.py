from io import BytesIO
from reportlab.lib.pagesizes import LETTER
from reportlab.pdfgen import canvas
from src.models.intel_record import IntelRecord


def render_pdf(record: IntelRecord) -> bytes:
    buf = BytesIO()
    c = canvas.Canvas(buf, pagesize=LETTER)

    y = 750
    c.drawString(50, y, f"IOC: {record.ioc}")
    y -= 20
    c.drawString(50, y, f"Type: {record.ioc_type}")
    y -= 20
    c.drawString(50, y, f"Schema version: {record.schema_version}")
    y -= 20
    c.drawString(50, y, f"Timestamp: {record.timestamp.isoformat()}")
    y -= 20
    c.drawString(50, y, f"Risk: {record.risk_level} ({record.risk_score})")
    y -= 30

    c.drawString(50, y, "Categories:")
    y -= 20
    for ccat in record.categories:
        c.drawString(70, y, f"- {ccat}")
        y -= 15

    y -= 20
    c.drawString(50, y, "Sources:")
    y -= 20
    for name, src in record.sources.items():
        c.drawString(70, y, f"{name}: {src.verdict} ({src.score}, conf={src.confidence})")
        y -= 15

    if record.notes:
        y -= 20
        c.drawString(50, y, "Notes:")
        y -= 20
        for line in record.notes.splitlines():
            c.drawString(70, y, line)
            y -= 15

    c.showPage()
    c.save()
    return buf.getvalue()
