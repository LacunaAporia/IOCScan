from datetime import datetime
from typing import List
from src.models.source_result import SourceResult
from src.models.intel_record import IntelRecord
from src.orchestrator.risk_engine import aggregate_risk, risk_level_from_score
from src.logging.logger import get_logger

log = get_logger("orchestrator.correlate")


def correlate(ioc: str, ioc_type: str, results: List[SourceResult], notes: str = "") -> IntelRecord:
    categories = sorted({c for r in results for c in r.categories})
    score = aggregate_risk(results)
    level = risk_level_from_score(score)

    record = IntelRecord(
        schema_version=1,
        ioc=ioc,
        ioc_type=ioc_type,
        timestamp=datetime.utcnow(),
        risk_level=level,
        risk_score=score,
        categories=categories,
        sources={r.source: r for r in results},
        notes=notes,
    )

    log.info(f"Correlated {ioc} → level={level}, score={score}")
    return record
