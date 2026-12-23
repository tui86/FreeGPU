"""Các enum trạng thái điều phối job."""

from enum import Enum


class OrchestrationStatus(str, Enum):
    """Trạng thái hiện tại của một chu kỳ điều phối."""

    CONTINUE = "CONTINUE"
    WAITING = "WAITING"
    COMPLETED = "COMPLETED"
    FAILED = "FAILED"
    RECONCILIATION_REQUIRED = "RECONCILIATION_REQUIRED"
    RETRY_SCHEDULED = "RETRY_SCHEDULED"