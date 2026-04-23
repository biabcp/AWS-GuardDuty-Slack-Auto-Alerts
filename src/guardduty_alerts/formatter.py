from datetime import UTC, datetime


def _truncate(text: str, limit: int = 1500) -> str:
    if len(text) <= limit:
        return text
    return f"{text[: limit - 3]}..."


def build_slack_payload(finding: dict, environment: str, channel: str | None = None) -> dict:
    severity = finding.get("severity", "unknown")
    title = finding.get("title", "GuardDuty finding")
    description = _truncate(finding.get("description", "No description supplied."))
    region = finding.get("region", "unknown")
    finding_id = finding.get("id", "unknown")
    account_id = finding.get("accountId", "unknown")
    finding_type = finding.get("type", "unknown")

    color = "#d00000" if float(severity or 0) >= 7 else "#f39c12"

    payload = {
        "text": f"[{environment}] GuardDuty finding detected: {title}",
        "attachments": [
            {
                "color": color,
                "fields": [
                    {"title": "Severity", "value": str(severity), "short": True},
                    {"title": "Region", "value": region, "short": True},
                    {"title": "Account", "value": account_id, "short": True},
                    {"title": "Type", "value": finding_type, "short": False},
                    {"title": "Finding ID", "value": finding_id, "short": False},
                    {"title": "Description", "value": description, "short": False},
                    {
                        "title": "Reported (UTC)",
                        "value": datetime.now(UTC).isoformat(),
                        "short": True,
                    },
                ],
            }
        ],
    }

    if channel:
        payload["channel"] = channel

    return payload
