import argparse
import csv
import json
import os
import sys
import time

from client import request


VALID_VERSIONS = {
    "outdatedVersion",
    "latestVersion",
    "controlledLatestVersion",
    "unknownVersions",
}


def _parse_param(value):
    try:
        return json.loads(value)
    except json.JSONDecodeError:
        return value


def _bucket_for_item(item):
    component_version = (
        (item.get("eppAgent") or {}).get("componentVersion") or "unknownVersions"
    )
    if component_version not in VALID_VERSIONS:
        return "unknownVersions"
    return component_version


def main():
    parser = argparse.ArgumentParser(
        description="Split endpoints by eppAgent.componentVersion.",
    )
    parser.add_argument(
        "--param",
        action="append",
        default=[],
        help="Query param as key=value. Repeatable. Values can be JSON.",
    )
    parser.add_argument(
        "--output-dir",
        default="output",
        help="Directory for output files (default: output).",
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
    items = (payload or {}).get("items", [])
    buckets = {name: [] for name in VALID_VERSIONS}
    for item in items:
        buckets[_bucket_for_item(item)].append(item)

    os.makedirs(args.output_dir, exist_ok=True)
    timestamp = time.strftime("%Y-%m-%d-%H-%M")
    headers = [
        "endpointName",
        "agentUpdateStatus",
        "eppAgent.componentUpdatePolicy",
        "eppAgent.componentVersion",
        "lastConnectedDateTime",
        "status",
    ]
    for name in sorted(buckets.keys()):
        output_path = os.path.join(args.output_dir, f"{timestamp}-{name}.csv")
        with open(output_path, "w", newline="", encoding="utf-8") as handle:
            writer = csv.writer(handle)
            writer.writerow(headers)
            for item in buckets[name]:
                epp_agent = item.get("eppAgent") or {}
                writer.writerow(
                    [
                        item.get("endpointName"),
                        item.get("agentUpdateStatus"),
                        epp_agent.get("componentUpdatePolicy"),
                        epp_agent.get("componentVersion"),
                        epp_agent.get("lastConnectedDateTime"),
                        epp_agent.get("status"),
                    ]
                )

    print(
        json.dumps(
            {name: len(items) for name, items in buckets.items()},
            indent=2,
            sort_keys=True,
        )
    )
    return 0 if status < 400 else 1


if __name__ == "__main__":
    raise SystemExit(main())
