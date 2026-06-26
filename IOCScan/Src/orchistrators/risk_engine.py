from typing import List
from src.models.source_result import SourceResult

SOURCE_WEIGHTS: dict[str, float] = {
    "virustotal": 1.0,
    "abuseipdb": 0.9,
    "urlscan":   0.8,
    "rdap":      0.3,
    "shodan":    0.7,
}


def risk_level_from_score(score: int) -> str:
    if score >= 75:
        return "critical"
    if score >= 50:
        return "high"
    if score >= 25:
        return "medium"
    return "low"


def aggregate_risk(results: List[SourceResult]) -> int:
    if not results:
        return 0

    weighted_scores: list[float] = []
    total_weights = 0.0

    for r in results:
        base_weight = SOURCE_WEIGHTS.get(r.source, 0.5)
        effective_weight = base_weight * r.confidence
        weighted_scores.append(r.score * effective_weight)
        total_weights += effective_weight

    if total_weights == 0.0:
        return 0

    return int(sum(weighted_scores) / total_weights)
