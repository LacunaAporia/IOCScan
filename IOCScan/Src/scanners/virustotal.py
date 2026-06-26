import requests
from src.scanners._common import _save_raw, _handle_response
from src.models.raw_source_data import RawSourceData
from src.errors.model import ScannerTimeoutError
from src.config.settings import SETTINGS
from src.logging.logger import get_logger

log = get_logger("scanner.virustotal")


def fetch_virustotal(ioc: str) -> RawSourceData:
    url = f"https://www.virustotal.com/api/v3/ip_addresses/{ioc}"
    headers = {"x-apikey": SETTINGS.vt_api_key}

    try:
        resp = requests.get(url, headers=headers, timeout=SETTINGS.request_timeout_seconds)
    except requests.Timeout:
        raise ScannerTimeoutError("virustotal", "Request timed out")

    data = _handle_response("virustotal", resp)
    path = _save_raw("virustotal", ioc, data)
    log.info(f"Fetched VirusTotal data for {ioc}")

    return RawSourceData(source="virustotal", json=data, raw_path=path)
