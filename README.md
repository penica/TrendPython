# Trend Micro Vision One Scripts

Small, focused Python scripts for Trend Micro Vision One (XDR) API calls.

## Setup

Create and activate a local venv, then install deps:

```bash
python3 -m venv /root/vision_one/.venv
/root/vision_one/.venv/bin/python -m pip install -r /root/vision_one/requirements.txt
```

## Configuration

Create a `.env` file in `/root/vision_one` with your region base URL and API key.
You can start by copying the example file:

```bash
cp /root/vision_one/.env.example /root/vision_one/.env
```

Edit `/root/vision_one/.env` and set your token:

```
VISION_ONE_BASE_URL=https://api.eu.xdr.trendmicro.com/
VISION_ONE_API_KEY=YOUR_TOKEN_HERE
```

The config loader uses `python-dotenv` and reads `.env` automatically.

## Scripts

Get endpoint list:

```bash
cd /root/vision_one
./.venv/bin/python -m scripts.get_endpoint_list
```

Optional query params (repeatable):

```bash
./.venv/bin/python -m scripts.get_endpoint_list --param top=100 --param skip=0
```

Write a CSV snapshot (flattens all fields into columns):

```bash
./.venv/bin/python -m scripts.get_endpoint_list --write-csv
```

Custom CSV path:

```bash
./.venv/bin/python -m scripts.get_endpoint_list --write-csv --csv-path output/endpoints.csv
```

Split endpoints into four CSV files by `eppAgent.componentVersion`:

```bash
./.venv/bin/python -m scripts.split_endpoints_by_component_version
```

Files are written to `output/` with a `YYYY-MM-DD-HH-MM-` prefix, for example:

```
output/2025-01-09-12-30-latestVersion.csv
```

## Notes

- Scripts use the standard `Authorization: Bearer <token>` header.
- The base URL and API key are loaded from environment variables.
