from src.models.raw_source_data import RawSourceData
from src.normalizers.vt_normalizer import normalize_virustotal


def test_vt_normalizer_unknown():
    raw = RawSourceData(source="virustotal", json={}, raw_path="x")
    res = normalize_virustotal(raw)
    assert res.verdict in ("unknown", "clean")
    assert 0 <= res.score <= 100
