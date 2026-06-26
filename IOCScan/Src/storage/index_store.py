import os
from datetime import datetime
import pandas as pd
from src.config.settings import SETTINGS
from src.logging.logger import get_logger

log = get_logger("storage.index")


def _ensure_index_dir():
    os.makedirs(os.path.dirname(SETTINGS.index_path), exist_ok=True)


def append_to_index(record_path: str, ioc: str, ioc_type: str, risk_level: str, risk_score: int):
    _ensure_index_dir()
    row = {
        "ioc": ioc,
        "ioc_type": ioc_type,
        "risk_level": risk_level,
        "risk_score": risk_score,
        "record_path": record_path,
        "timestamp": datetime.utcnow(),
    }

    if os.path.exists(SETTINGS.index_path):
        df = pd.read_parquet(SETTINGS.index_path)
        df = pd.concat([df, pd.DataFrame([row])], ignore_index=True)
    else:
        df = pd.DataFrame([row])

    df.to_parquet(SETTINGS.index_path)
    log.info(f"Appended {ioc} to index at {SETTINGS.index_path}")


def load_index() -> pd.DataFrame:
    if not os.path.exists(SETTINGS.index_path):
        return pd.DataFrame(columns=["ioc", "ioc_type", "risk_level", "risk_score", "record_path", "timestamp"])
    return pd.read_parquet(SETTINGS.index_path)


def find_latest(ioc: str):
    df = load_index()
    subset = df[df["ioc"] == ioc]
    if subset.empty:
        return None
    return subset.sort_values("timestamp", ascending=False).iloc[0]


def list_index_filtered(risk: str | None, type_: str | None, since: str | None, limit: int):
    df = load_index()
    if risk:
        df = df[df["risk_level"] == risk]
    if type_:
        df = df[df["ioc_type"] == type_]
    if since:
        df = df[df["timestamp"] >= datetime.fromisoformat(since)]
    return df.sort_values("timestamp", ascending=False).head(limit)
