
"""Định nghĩa giao diện trừu tượng cho các adapter backend."""

from abc import ABC, abstractmethod

from backends.schemas import (
    BackendType,
    SubmissionRequest,
    SubmissionResult,
    BackendStatusResult,
    CancellationResult,
)


class BackendAdapter(ABC):
    """
    Abstract interface cho các backend.

    Mỗi backend cụ thể phải triển khai đầy đủ
    các phương thức được định nghĩa tại đây.
    """

    @property
    @abstractmethod
    def backend_name(self) -> BackendType:
        """
        Trả về loại backend mà adapter quản lý.

        Args:
            Không có.

        Returns:
            BackendType: Loại backend được adapter hỗ trợ.
        """
        pass
        
    @abstractmethod
    def submit(
        self,
        request: SubmissionRequest
    ) -> SubmissionResult:
        """
        Gửi yêu cầu thực thi Job đến backend.

        Args:
            request (SubmissionRequest): Yêu cầu thực thi cần gửi.

        Returns:
            SubmissionResult: Kết quả tiếp nhận yêu cầu.
        """
        pass

    @abstractmethod
    def get_status(
        self,
        backend_job_id: str,
        session_id: str | None = None
    ) -> BackendStatusResult:
        """
        Truy vấn trạng thái thực thi trên backend.

        Args:
            backend_job_id (str): ID tác vụ trên backend.
            session_id (str | None): ID phiên thực thi, nếu backend yêu cầu.

        Returns:
            BackendStatusResult: Trạng thái thực thi hiện tại.
        """
        pass

    @abstractmethod
    def cancel(
        self,
        backend_job_id: str,
        session_id: str | None = None
    ) -> CancellationResult:
        """
        Gửi yêu cầu hủy tác vụ trên backend.

        Args:
            backend_job_id (str): ID tác vụ trên backend.
            session_id (str | None): ID phiên thực thi, nếu backend yêu cầu.

        Returns:
            CancellationResult: Kết quả yêu cầu hủy.
        """
        pass
