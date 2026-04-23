# AWS GuardDuty Slack Auto Alerts

Production-ready AWS GuardDuty alerting pipeline that consumes **EventBridge GuardDuty findings** and sends formatted notifications to **Slack**.

## Why this version is production-focused

- Event-driven design (no polling loops or cron scripts).
- Typed Python package with tests and lint configuration.
- Explicit environment-driven configuration.
- Deployment-ready AWS SAM template.
- Safer defaults (timeouts, dry-run mode, structured logs).

## Project layout

```
.
├── src/guardduty_alerts/
│   ├── cli.py
│   ├── config.py
│   ├── formatter.py
│   ├── handler.py
│   └── notifier.py
├── tests/
├── template.yaml
├── pyproject.toml
└── .env.example
```

## Prerequisites

- Python 3.11+
- AWS account with GuardDuty enabled
- Slack incoming webhook URL

## Local development

1. Create a virtual environment and install dev dependencies:

```bash
python -m venv .venv
source .venv/bin/activate
pip install -e '.[dev]'
```

2. Copy environment file and set values:

```bash
cp .env.example .env
```

3. Run tests:

```bash
pytest
```

## Runtime configuration

| Variable | Required | Description |
| --- | --- | --- |
| `SLACK_WEBHOOK_URL` | Yes | Slack incoming webhook URL |
| `SLACK_CHANNEL` | No | Override channel configured in Slack app |
| `APP_ENV` | No | Environment label in messages (default `production`) |
| `DRY_RUN` | No | When `true`, logs payload and skips Slack send |

## Deploy with AWS SAM

```bash
sam build
sam deploy --guided
```

The included `template.yaml` sets up:

- Lambda function (`guardduty_alerts.handler.lambda_handler`)
- EventBridge rule for `aws.guardduty` findings
- Baseline execution role

## Manual invocation for local event files

```bash
guardduty-alerts path/to/event.json
```

## Security notes

- Keep Slack webhook URL in Secrets Manager, not plain text.
- Restrict IAM role permissions to only what the function needs.
- Route logs to a retention-managed CloudWatch log group.

## License

MIT
