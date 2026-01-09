import argparse
import json
import sys

from client import request


def _parse_param(value):
    try:
        return json.loads(value)
    except json.JSONDecodeError:
        return value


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
    print(json.dumps(payload, indent=2, sort_keys=True))
    return 0 if status < 400 else 1


if __name__ == "__main__":
    raise SystemExit(main())
