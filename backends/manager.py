"""Lựa chọn backend phù hợp và chuyển tiếp thao tác đến adapter."""

from backends.schemas import (
    BackendType,
    SubmissionRequest,
    SubmissionResult,
    BackendStatusResult,
    CancellationResult,
)

from backends.base import BackendAdapter

from backends.exceptions import (
    BackendNotRegisteredError,
    BackendAlreadyRegisteredError,
)

class BackendManager:
    """Quản lý registry và điều phối các thao tác backend."""

    def __init__(self):
        """Khởi tạo registry backend rỗng.

        Args:
            Không có.

        Returns:
            None.
        """
        self._backends: dict[BackendType, BackendAdapter] = {}

    def register_backend(self, adapter: BackendAdapter) -> None:
        """Đăng ký một BackendAdapter vào registry.

        Args:
            adapter (BackendAdapter): Adapter backend cần đăng ký.

        Returns:
            None.
        """
        if not isinstance(adapter, BackendAdapter):
            raise TypeError("Adapter must be BackendAdapter type.")
        backend_type = adapter.backend_name

        if not isinstance(backend_type, BackendType):
            raise TypeError("adapter.backend_name must be BackendType.")
        if backend_type in self._backends:
            raise BackendAlreadyRegisteredError('Backend already registered error.')
        self._backends[backend_type] = adapter

    def get_backend(self, backend_name: BackendType) -> BackendAdapter:
        """Truy xuất adapter theo loại backend.

        Args:
            backend_name (BackendType): Loại backend cần lấy.

        Returns:
            BackendAdapter: Adapter đã được đăng ký.
        """
        if not isinstance(backend_name, BackendType):
            raise TypeError("backend_name must be BackendType type.")
        backend_adapter = self._backends.get(backend_name)
        if backend_adapter is None:
            raise BackendNotRegisteredError('Nonexistence BackendAdapter')
        return backend_adapter

    def submit(self, backend_name: BackendType, request: SubmissionRequest) -> SubmissionResult:
        """Chuyển yêu cầu thực thi đến backend được chọn.

        Args:
            backend_name (BackendType): Loại backend xử lý yêu cầu.
            request (SubmissionRequest): Yêu cầu thực thi cần gửi.

        Returns:
            SubmissionResult: Kết quả tiếp nhận yêu cầu.
        """
        if not isinstance(request, SubmissionRequest):
            raise TypeError('Request must be SubmissionRequest type')
        backend_adapter = self.get_backend(backend_name)
        submission_request = backend_adapter.submit(request)
        return submission_request

    def get_status(self, backend_name: BackendType, backend_job_id: str, session_id: str | None = None) -> BackendStatusResult:
        """Truy vấn trạng thái thực thi từ backend được chọn.

        Args:
            backend_name (BackendType): Loại backend cần truy vấn.
            backend_job_id (str): ID tác vụ trên backend.
            session_id (str | None): ID phiên thực thi, nếu cần.

        Returns:
            BackendStatusResult: Trạng thái thực thi hiện tại.
        """
        if not isinstance(backend_name, BackendType):
            raise TypeError('backend_name must be BackendType type')
        if not isinstance(backend_job_id, str):
            raise TypeError('backend_job_id must be str type')
        if session_id is not None and not isinstance(session_id, str):
            raise TypeError('session_id must be str type or None')
        if not backend_job_id.strip():
            raise ValueError('backend_job_id cannot be empty')
        if session_id is not None and not session_id.strip():
            raise ValueError("session_id cannot be empty.")
        backend_adapter = self.get_backend(backend_name)
        status_result = backend_adapter.get_status(backend_job_id, session_id)
        return status_result

    def cancel(self, backend_name: BackendType, backend_job_id: str, session_id: str | None = None) -> CancellationResult:
        """Yêu cầu backend hủy một phiên thực thi.

        Args:
            backend_name (BackendType): Loại backend cần gọi.
            backend_job_id (str): ID tác vụ trên backend.
            session_id (str | None): ID phiên thực thi, nếu cần.

        Returns:
            CancellationResult: Kết quả yêu cầu hủy.
        """
        if not isinstance(backend_name, BackendType):
            raise TypeError('backend_name must be BackendType type')
        if not isinstance(backend_job_id, str):
            raise TypeError('backend_job_id must be str type')
        if session_id is not None and not isinstance(session_id, str):
            raise TypeError('session_id must be str type or None')
        if not backend_job_id.strip():
            raise ValueError('backend_job_id cannot be empty')
        if session_id is not None and not session_id.strip():
            raise ValueError("session_id cannot be empty.")
        backend_adapter = self.get_backend(backend_name)
        cancellation_result = backend_adapter.cancel(backend_job_id, session_id)
        return cancellation_result

    def get_registered_backends(self) -> list[BackendType]:
        """Lấy danh sách các backend đã đăng ký.

        Returns:
            list[BackendType]: Danh sách backend đã đăng ký.
        """
        return list(self._backends.keys())