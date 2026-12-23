"""Chứa các quy tắc quyết định của hệ thống."""

from dataclasses import dataclass


@dataclass
class RetryDecision:
    """Quyết định có nên thử lại và backend tiếp theo."""

    allowed: bool
    reason: str
    next_backend: str | None = None