"""Simple Telegram Bot API client example.

This module shows how to connect to the Telegram Bot API using only the
``requests`` library. It demonstrates sending a plain text message to a chat
via the ``sendMessage`` endpoint.
"""

from __future__ import annotations

import os
from dataclasses import dataclass
from typing import Optional

import requests


@dataclass
class TelegramBotClient:
    """Minimal client for interacting with the Telegram Bot API."""

    token: str
    api_url: str = "https://api.telegram.org"

    def _build_url(self, method: str) -> str:
        return f"{self.api_url}/bot{self.token}/{method}"

    def send_message(self, chat_id: str, text: str, parse_mode: Optional[str] = None) -> dict:
        """Send a text message using the ``sendMessage`` endpoint."""

        payload: dict[str, str] = {
            "chat_id": chat_id,
            "text": text,
        }
        if parse_mode:
            payload["parse_mode"] = parse_mode

        response = requests.post(self._build_url("sendMessage"), json=payload, timeout=10)
        response.raise_for_status()
        return response.json()


def main() -> None:
    """Send a test message using credentials from environment variables."""

    token = os.environ["TELEGRAM_BOT_TOKEN"]
    chat_id = os.environ["TELEGRAM_CHAT_ID"]

    client = TelegramBotClient(token=token)
    result = client.send_message(chat_id=chat_id, text="Xin chào từ Telegram Bot API!")
    print(result)


if __name__ == "__main__":
    main()
