from __future__ import annotations

import json
import logging

from guardduty_alerts.config import Settings
from guardduty_alerts.formatter import build_slack_payload
from guardduty_alerts.notifier import SlackNotifier

logger = logging.getLogger()
logger.setLevel(logging.INFO)


def _extract_finding(event: dict) -> dict:
    detail = event.get("detail")
    if not isinstance(detail, dict):
        raise ValueError("GuardDuty event missing detail payload")
    if detail.get("service", {}).get("serviceName") not in (None, "guardduty"):
        logger.warning(
            "Unexpected service type in event",
            extra={"detail_type": detail.get("type")},
        )
    return detail


def lambda_handler(event: dict, _context: object) -> dict:
    settings = Settings.from_env()
    finding = _extract_finding(event)
    payload = build_slack_payload(finding, settings.environment, settings.slack_channel)

    if settings.dry_run:
        logger.info("DRY_RUN enabled, Slack send skipped", extra={"payload": payload})
    else:
        SlackNotifier(settings.slack_webhook_url).send(payload)

    result = {
        "status": "ok",
        "finding_id": finding.get("id"),
        "severity": finding.get("severity"),
    }
    logger.info("Finding processed", extra={"result": result})
    return result


def healthcheck() -> str:
    return json.dumps({"status": "ok"})
