from __future__ import annotations

import os
from dataclasses import dataclass


@dataclass(frozen=True)
class Settings:
    slack_webhook_url: str
    slack_channel: str | None
    environment: str
    sns_topic_arn: str | None
    dry_run: bool

    @classmethod
    def from_env(cls) -> Settings:
        webhook = os.getenv("SLACK_WEBHOOK_URL", "").strip()
        if not webhook:
            raise ValueError("SLACK_WEBHOOK_URL is required")

        return cls(
            slack_webhook_url=webhook,
            slack_channel=os.getenv("SLACK_CHANNEL") or None,
            environment=os.getenv("APP_ENV", "production"),
            sns_topic_arn=os.getenv("SNS_TOPIC_ARN") or None,
            dry_run=os.getenv("DRY_RUN", "false").lower() == "true",
        )
