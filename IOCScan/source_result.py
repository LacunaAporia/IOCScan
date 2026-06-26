from dataclasses import dataclass
from typing import List


@dataclass(frozen=True)
class SourceResult:
    source: str
    verdict: str
    score: int            # 0–100
    confidence: float     # 0.0–1.0
    categories: List[str]
    raw_path: str
