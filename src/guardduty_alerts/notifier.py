from __future__ import annotations

import json
import logging
from urllib import request

logger = logging.getLogger(__name__)


class SlackNotifier:
    def __init__(self, webhook_url: str, timeout: float = 8.0) -> None:
        self.webhook_url = webhook_url
        self.timeout = timeout

    def send(self, payload: dict) -> None:
        data = json.dumps(payload).encode("utf-8")
        req = request.Request(
            self.webhook_url,
            data=data,
            headers={"Content-Type": "application/json"},
            method="POST",
        )
        with request.urlopen(req, timeout=self.timeout) as response:  # nosec B310
            status = response.status
            body = response.read().decode("utf-8", errors="replace")

        if status >= 400:
            raise RuntimeError(f"Slack notification failed with HTTP {status}: {body}")

        logger.info("Slack notification sent", extra={"status": status})
