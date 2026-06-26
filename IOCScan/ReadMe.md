# IOCScan — Multi‑Source IOC Intelligence Pipeline

IOCScan is a typed, modular, multi‑source IOC enrichment tool:

- Validates IOCs (IP, domain, URL)
- Queries multiple intel sources (VirusTotal, AbuseIPDB, URLScan, RDAP, Shodan)
- Normalizes vendor JSON into a canonical schema
- Correlates results and computes a composite risk score
- Stores records and exposes them via a CLI (`scan`, `show`, `list`, `batch`)
- Renders ASCII and PDF reports

## Architecture

Pipeline:

1. IOC validator
2. Scanner registry + scanner implementations
3. JSON normalizers → `SourceResult`
4. Correlation engine + risk engine → `IntelRecord`
5. Storage (record + index)
6. Renderers (ASCII, PDF) + output router
7. CLI commands
8. Config loader + error model + logging

## Quick start

```bash
python -m venv .venv
source .venv/bin/activate
pip install -e .

cp .env.example .env
# fill in API keys

iocscan scan --ip 8.8.8.8 --out ascii --save
iocscan show 8.8.8.8 --latest
iocscan list --risk high
iocscan batch --file iocs.txt
