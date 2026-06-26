import os
import json
import time
import requests
from typing import Any
from src.models.raw_source_data import RawSourceData
from src.errors.model import (
    ScannerError,
    ScannerTimeoutError,
    ScannerAuthError,
    ScannerRateLimitError,
)
from src.logging.logger import get_logger

log = get_logger("scanners")


def _save_raw(source: str, ioc: str, payload: dict) -> str:
    ts = int(time.time())
    dirname = os.path.join("data", "raw", source)
    os.makedirs(dirname, exist_ok=True)
    path = os.path.join(dirname, f"{ioc}_{ts}.json")
    with open(path, "w") as f:
        json.dump(payload, f, indent=2)
    log.info(f"Saved raw {source} JSON for {ioc} to {path}")
    return path


def _handle_response(source: str, resp: requests.Response) -> dict:
    if resp.status_code == 401:
        raise ScannerAuthError(source, "Unauthorized (401)")
    if resp.status_code == 429:
        raise ScannerRateLimitError(source, "Rate limited (429)")
    if resp.status_code >= 500:
        raise ScannerError(source, f"Server error {resp.status_code}")

    try:
        return resp.json()
    except ValueError:
        raise ScannerError(source, "Invalid JSON response")
