import argparse
import csv
import json
import os
import sys

from client import request


def _parse_param(value):
    try:
        return json.loads(value)
    except json.JSONDecodeError:
        return value


def _flatten(value, prefix, out):
    if isinstance(value, dict):
        if not value and prefix:
            out[prefix] = "{}"
            return
        for key, child in value.items():
            next_prefix = f"{prefix}.{key}" if prefix else str(key)
            _flatten(child, next_prefix, out)
        return
    if isinstance(value, list):
        if not value and prefix:
            out[prefix] = "[]"
            return
        for index, child in enumerate(value):
            next_prefix = f"{prefix}[{index}]" if prefix else f"[{index}]"
            _flatten(child, next_prefix, out)
        return
    out[prefix] = value


def main():
    parser = argparse.ArgumentParser(
        description="Get Vision One endpoint list.",
    )
    parser.add_argument(
        "--param",
        action="append",
        default=[],
        help="Query param as key=value. Repeatable. Values can be JSON.",
    )
    parser.add_argument(
        "--write-csv",
        action="store_true",
        help="Write full response items to CSV.",
    )
    parser.add_argument(
        "--csv-path",
        default="output/endpoint_list.csv",
        help="CSV output path (default: output/endpoint_list.csv).",
    )
    args = parser.parse_args()

    params = {}
    for item in args.param:
        if "=" not in item:
            print(f"Invalid --param '{item}'. Use key=value.", file=sys.stderr)
            return 2
        key, value = item.split("=", 1)
        params[key] = _parse_param(value)

    status, payload = request(
        "GET",
        "/v3.0/endpointSecurity/endpoints",
        params=params or None,
    )
    if args.write_csv:
        csv_path = args.csv_path
        os.makedirs(os.path.dirname(csv_path) or ".", exist_ok=True)
        items = (payload or {}).get("items", [])
        flat_items = []
        all_keys = set()
        for item in items:
            flat = {}
            _flatten(item, "", flat)
            flat_items.append(flat)
            all_keys.update(flat.keys())
        headers = sorted(all_keys)
        with open(csv_path, "w", newline="", encoding="utf-8") as handle:
            writer = csv.writer(handle)
            writer.writerow(headers)
            for flat in flat_items:
                row = []
                for key in headers:
                    value = flat.get(key)
                    if isinstance(value, (dict, list)):
                        row.append(json.dumps(value, ensure_ascii=True))
                    else:
                        row.append(value)
                writer.writerow(row)
    print(json.dumps(payload, indent=2, sort_keys=True))
    return 0 if status < 400 else 1


if __name__ == "__main__":
    raise SystemExit(main())
