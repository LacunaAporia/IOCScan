from typing import List
from src.models.source_result import SourceResult
from src.models.raw_source_data import RawSourceData
from src.models.intel_record import IntelRecord
from src.normalizers.vt_normalizer import normalize_virustotal
from src.normalizers.abuse_normalizer import normalize_abuseipdb
from src.normalizers.urlscan_normalizer import normalize_urlscan
from src.normalizers.rdap_normalizer import normalize_rdap
from src.normalizers.shodan_normalizer import normalize_shodan
from src.scanners.virustotal import fetch_virustotal
from src.scanners.abuseipdb import fetch_abuseipdb
from src.scanners.urlscan import fetch_urlscan
from src.scanners.rdap import fetch_rdap
from src.scanners.shodan import fetch_shodan
from src.orchestrator.correlate import correlate
from src.storage.record_store import save_record
from src.storage.index_store import append_to_index
from src.logging.logger import get_logger

log = get_logger("orchestrator.scan")


def run_scan(ioc: str, sources: List[str] | None, notes: str = "") -> IntelRecord:
    # naive IOC type inference for PoC
    if "://" in ioc:
        ioc_type = "url"
    elif "." in ioc and not ioc.replace(".", "").isdigit():
        ioc_type = "domain"
    else:
        ioc_type = "ip"

    scanner_map = {
        "virustotal": fetch_virustotal,
        "abuseipdb": fetch_abuseipdb,
        "urlscan": fetch_urlscan,
        "rdap": fetch_rdap,
        "shodan": fetch_shodan,
    }

    normalizer_map = {
        "virustotal": normalize_virustotal,
        "abuseipdb": normalize_abuseipdb,
        "urlscan": normalize_urlscan,
        "rdap": normalize_rdap,
        "shodan": normalize_shodan,
    }

    if sources is None:
        if ioc_type == "ip":
            sources = ["virustotal", "abuseipdb", "rdap", "shodan"]
        elif ioc_type == "domain":
            sources = ["virustotal", "urlscan", "rdap"]
        else:
            sources = ["urlscan", "virustotal"]

    raw_results: list[RawSourceData] = []
    for s in sources:
        fn = scanner_map.get(s)
        if not fn:
            continue
        log.info(f"Scanning {ioc} with {s}")
        raw_results.append(fn(ioc))

    normalized: list[SourceResult] = []
    for raw in raw_results:
        nfn = normalizer_map[raw.source]
        normalized.append(nfn(raw))

    record = correlate(ioc, ioc_type, normalized, notes=notes)
    path = save_record(record)
    append_to_index(path, record.ioc, record.ioc_type, record.risk_level, record.risk_score)
    return record
