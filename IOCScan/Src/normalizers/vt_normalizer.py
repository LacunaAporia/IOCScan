from src.models.raw_source_data import RawSourceData
from src.models.source_result import SourceResult
from src.logging.logger import get_logger

log = get_logger("normalizer.virustotal")


def normalize_virustotal(raw: RawSourceData) -> SourceResult:
    data = raw.json.get("data", {})
    attrs = data.get("attributes", {})
    stats = attrs.get("last_analysis_stats", {})

    malicious = stats.get("malicious", 0)
    suspicious = stats.get("suspicious", 0)
    harmless = stats.get("harmless", 0)
    total = malicious + suspicious + harmless

    if total > 0:
        score = int((malicious / total) * 100)
        verdict = "malicious" if malicious > 0 else "clean"
        confidence = 1.0
    else:
        score = 0
        verdict = "unknown"
        confidence = 0.0

    log.info(f"Normalized VirusTotal for {raw.raw_path}: verdict={verdict}, score={score}")

    return SourceResult(
        source="virustotal",
        verdict=verdict,
        score=score,
        confidence=confidence,
        categories=[],
        raw_path=raw.raw_path,
    )
