"""Chuẩn hóa và phân loại event của backend."""

from dataclasses import dataclass
from datetime import datetime
from typing import Any


@dataclass
class BackendEvent:
    """Dữ liệu sự kiện được backend phát sinh."""

    event_id: str
    event_type: str
    job_id: str
    attempt_id: str
    backend: str
    occurred_at: datetime
    payload: dict[str, Any] | None = None