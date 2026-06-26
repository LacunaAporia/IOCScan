import os
import json
from dataclasses import asdict
from datetime import datetime
from src.models.intel_record import IntelRecord
from src.errors.model import RecordWriteError, RecordReadError
from src.config.settings import SETTINGS
from src.logging.logger import get_logger

log = get_logger("storage.record")


def save_record(record: IntelRecord) -> str:
    os.makedirs(SETTINGS.records_dir, exist_ok=True)
    ts = record.timestamp.isoformat().replace(":", "-")
    filename = f"{record.ioc}_{ts}.json"
    path = os.path.join(SETTINGS.records_dir, filename)

    try:
        with open(path, "w") as f:
            json.dump(asdict(record), f, indent=2, default=str)
    except OSError:
        raise RecordWriteError(path)

    record.record_path = path
    log.info(f"Saved record for {record.ioc} to {path}")
    return path


def load_record(path: str) -> IntelRecord:
    try:
        with open(path, "r") as f:
            data = json.load(f)
    except OSError:
        raise RecordReadError(path)

    record = IntelRecord(
        schema_version=data.get("schema_version", 1),
        ioc=data["ioc"],
        ioc_type=data["ioc_type"],
        timestamp=datetime.fromisoformat(data["timestamp"]),
        risk_level=data["risk_level"],
        risk_score=data["risk_score"],
        categories=data.get("categories", []),
        sources={},  # sources can be rehydrated if needed
        notes=data.get("notes", ""),
        record_path=path,
    )
    return record
