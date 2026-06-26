from src.models.intel_record import IntelRecord


def render_ascii(record: IntelRecord) -> str:
    lines = [
        f"IOC:          {record.ioc}",
        f"Type:         {record.ioc_type}",
        f"Schema ver:   {record.schema_version}",
        f"Timestamp:    {record.timestamp.isoformat()}",
        f"Risk level:   {record.risk_level}",
        f"Risk score:   {record.risk_score}",
        "",
        "Categories:",
    ]
    for c in record.categories:
        lines.append(f"  - {c}")

    lines.append("")
    lines.append("Sources:")
    for name, src in record.sources.items():
        lines.append(f"  [{name}] verdict={src.verdict} score={src.score} conf={src.confidence}")

    if record.notes:
        lines.append("")
        lines.append("Notes:")
        lines.append(record.notes)

    return "\n".join(lines)
