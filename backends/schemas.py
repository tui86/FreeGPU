
"""Các enum và dataclass mô tả giao diện dữ liệu của backend."""

from dataclasses import dataclass
from enum import Enum


# ==================================================
# ENUMS
# ==================================================

class BackendType(str, Enum):
    """Các loại backend được hệ thống hỗ trợ."""

    LOCAL = "LOCAL"
    COLAB = "COLAB"
    KAGGLE = "KAGGLE"


class SubmissionStatus(str, Enum):
    """Trạng thái tiếp nhận một yêu cầu thực thi."""

    ACCEPTED = "ACCEPTED"
    REJECTED = "REJECTED"
    UNKNOWN = "UNKNOWN"


class BackendExecutionStatus(str, Enum):
    """Trạng thái thực thi của tác vụ trên backend."""

    PENDING = "PENDING"
    RUNNING = "RUNNING"
    COMPLETED = "COMPLETED"
    FAILED = "FAILED"
    CANCELLED = "CANCELLED"
    UNKNOWN = "UNKNOWN"


class CancellationStatus(str, Enum):
    """Trạng thái xử lý yêu cầu hủy tác vụ."""

    CONFIRMED = "CONFIRMED"
    REQUESTED = "REQUESTED"
    REJECTED = "REJECTED"
    UNKNOWN = "UNKNOWN"


# ==================================================
# SUBMISSION
# ==================================================

@dataclass(frozen=True)
class SubmissionRequest:
    """Dữ liệu cần thiết để gửi một yêu cầu thực thi."""

    job_id: str
    attempt_id: str
    config_path: str
    idempotency_key: str | None = None


@dataclass(frozen=True)
class SubmissionResult:
    """Kết quả tiếp nhận yêu cầu thực thi."""

    status: SubmissionStatus
    backend_job_id: str | None = None
    session_id: str | None = None
    message: str | None = None
    error_code: str | None = None

    def __post_init__(self):
        """Kiểm tra tính hợp lệ của kết quả tiếp nhận.

        Args:
            Không có.

        Returns:
            None.
        """
        if (
            self.status == SubmissionStatus.ACCEPTED
            and not self.backend_job_id
        ):
            raise ValueError(
                "ACCEPTED submission requires backend_job_id."
            )


# ==================================================
# EXECUTION STATUS
# ==================================================

@dataclass(frozen=True)
class BackendStatusResult:
    """Trạng thái thực thi của một tác vụ backend."""

    status: BackendExecutionStatus
    backend_job_id: str
    message: str | None = None


# ==================================================
# CANCELLATION
# ==================================================

@dataclass(frozen=True)
class CancellationResult:
    """Kết quả của yêu cầu hủy tác vụ."""

    status: CancellationStatus
    backend_job_id: str
    message: str | None = None
    error_code: str | None = None
