import os

from guardduty_alerts.handler import lambda_handler


def test_lambda_handler_dry_run(monkeypatch) -> None:
    monkeypatch.setenv("SLACK_WEBHOOK_URL", "https://example.test/webhook")
    monkeypatch.setenv("DRY_RUN", "true")
    monkeypatch.setenv("APP_ENV", "test")

    event = {
        "detail": {
            "id": "finding-123",
            "severity": 5,
            "title": "Test finding",
            "description": "desc",
            "region": "us-east-1",
            "accountId": "123",
            "type": "Recon:EC2/PortProbeUnprotectedPort",
            "service": {"serviceName": "guardduty"},
        }
    }

    result = lambda_handler(event, None)

    assert result["status"] == "ok"
    assert result["finding_id"] == "finding-123"


def test_lambda_handler_missing_detail_raises(monkeypatch) -> None:
    monkeypatch.setenv("SLACK_WEBHOOK_URL", "https://example.test/webhook")
    monkeypatch.setenv("DRY_RUN", "true")

    try:
        lambda_handler({}, None)
    except ValueError as exc:
        assert "missing detail" in str(exc)
    else:
        raise AssertionError("Expected ValueError")

    os.environ.pop("DRY_RUN", None)
