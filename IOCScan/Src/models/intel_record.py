from dataclasses import dataclass, field
from datetime import datetime
from typing import Dict
from .source_result import SourceResult


@dataclass
class IntelRecord:
    schema_version: int = 1

    ioc: str = ""
    ioc_type: str = ""
    timestamp: datetime = field(default_factory=datetime.utcnow)
    risk_level: str = ""
    risk_score: int = 0
    categories: list[str] = field(default_factory=list)
    sources: Dict[str, SourceResult] = field(default_factory=dict)
    notes: str = ""
    record_path: str = ""
