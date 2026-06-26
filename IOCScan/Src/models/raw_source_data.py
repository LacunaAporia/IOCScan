from dataclasses import dataclass


@dataclass(frozen=True)
class RawSourceData:
    source: str
    json: dict
    raw_path: str
