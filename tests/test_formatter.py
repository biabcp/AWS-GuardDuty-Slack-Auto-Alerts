from guardduty_alerts.formatter import build_slack_payload


def test_build_slack_payload_has_expected_fields() -> None:
    finding = {
        "severity": 8.5,
        "title": "EC2 instance communicating with C2",
        "description": "Example",
        "region": "us-east-1",
        "id": "finding-1",
        "accountId": "123456789012",
        "type": "Backdoor:EC2/C&CActivity.B!DNS",
    }

    payload = build_slack_payload(finding, "prod", "#security-alerts")

    assert payload["channel"] == "#security-alerts"
    assert payload["attachments"][0]["color"] == "#d00000"
    assert payload["attachments"][0]["fields"][0]["value"] == "8.5"
