from src.orchestrator.risk_engine import aggregate_risk, risk_level_from_score
from src.models.source_result import SourceResult


def test_risk_level_mapping():
    assert risk_level_from_score(10) == "low"
    assert risk_level_from_score(30) == "medium"
    assert risk_level_from_score(60) == "high"
    assert risk_level_from_score(90) == "critical"


def test_aggregate_risk_basic():
    results = [
        SourceResult("virustotal", "malicious", 90, 1.0, [], "x"),
        SourceResult("abuseipdb", "malicious", 80, 1.0, [], "y"),
    ]
    score = aggregate_risk(results)
    assert 80 <= score <= 90
