"""Mô tả kết quả của một thao tác điều phối."""

from dataclasses import dataclass
from typing import Optional

from core.orchestration.enums import OrchestrationStatus


@dataclass
class OrchestrationResult:
    """Kết quả điều phối cho một job."""

    job_id: str
    status: OrchestrationStatus
    message: Optional[str] = None