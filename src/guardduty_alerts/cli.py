from __future__ import annotations

import argparse
import json

from guardduty_alerts.handler import lambda_handler


def main() -> None:
    parser = argparse.ArgumentParser(description="Run GuardDuty alert handler locally.")
    parser.add_argument("event_json", help="Path to EventBridge GuardDuty event JSON file")
    args = parser.parse_args()

    with open(args.event_json, encoding="utf-8") as f:
        event = json.load(f)

    result = lambda_handler(event, None)
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
