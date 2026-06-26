import os
import json
from dataclasses import dataclass
from typing import Any, List


@dataclass(frozen=True)
class Settings:
    vt_api_key: str
    abuseipdb_api_key: str
    urlscan_api_key: str
    shodan_api_key: str

    request_timeout_seconds: int
    default_sources_ip: List[str]
    default_sources_domain: List[str]
    default_sources_url: List[str]

    records_dir: str
    index_path: str


class ConfigError(RuntimeError):
    pass


def load_settings() -> Settings:
    config_path = os.getenv("IOC_CONFIG_JSON")
    file_cfg: dict[str, Any] = {}

    if config_path:
        with open(config_path, "r") as f:
            file_cfg = json.load(f)

    def get(name: str, default: Any | None = None, required: bool = False) -> Any:
        if name in os.environ:
            return os.environ[name]
        if name in file_cfg:
            return file_cfg[name]
        if required and default is None:
            raise ConfigError(f"Missing required config value: {name}")
        return default

    return Settings(
        vt_api_key=get("VT_API_KEY", required=True),
        abuseipdb_api_key=get("ABUSEIPDB_API_KEY", required=True),
        urlscan_api_key=get("URLSCAN_API_KEY", required=True),
        shodan_api_key=get("SHODAN_API_KEY", required=True),
        request_timeout_seconds=int(get("REQUEST_TIMEOUT_SECONDS", 10)),
        default_sources_ip=get("DEFAULT_SOURCES_IP", "virustotal,abuseipdb,rdap,shodan").split(","),
        default_sources_domain=get("DEFAULT_SOURCES_DOMAIN", "virustotal,urlscan,rdap").split(","),
        default_sources_url=get("DEFAULT_SOURCES_URL", "urlscan,virustotal").split(","),
        records_dir=get("RECORDS_DIR", "data/records"),
        index_path=get("INDEX_PATH", "data/index.parquet"),
    )


SETTINGS = load_settings()
