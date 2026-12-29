"""Chứa các quy tắc quyết định của hệ thống."""

from dataclasses import dataclass
from backends.schemas import BackendType
from database.models import Job, JobAttempt
from core.enums import JobStatus, AttemptStatus

@dataclass(frozen=True)
class RetryDecision:
    """Quyết định có nên thử lại job và lý do tương ứng."""

    allowed: bool
    reason: str

@dataclass(frozen=True)
class BackendSelectionDecision:
    """Quyết định backend được chọn và lý do lựa chọn."""

    selected_backend: BackendType | None
    reason: str

class RetryPolicy:
    """Quy tắc quyết định có nên thử lại một job hay không."""

    def __init__(self, max_retries: int = 3):
        """Khởi tạo chính sách retry.

        Args:
            max_retries: Số lần retry tối đa, phải là số nguyên không âm.

        Raises:
            TypeError: Nếu ``max_retries`` không phải số nguyên.
            ValueError: Nếu ``max_retries`` là số âm.
        """
        if type(max_retries) is not int:
            raise TypeError('max_retries must be int.')
        if max_retries < 0:
            raise ValueError('max_retries must be a non-negative integer.')
        self.max_retries = max_retries

    def should_retry(self, job: Job, attempts: list[JobAttempt]) -> RetryDecision:
        """Xác định có nên retry job dựa trên trạng thái job và attempts.

        Args:
            job: Job cần xem xét.
            attempts: Danh sách các attempt đã xảy ra theo thứ tự thời gian.

        Returns:
            Quyết định retry cùng lý do tương ứng.

        Raises:
            TypeError: Nếu ``job`` không phải ``Job`` hoặc ``attempts`` không
                phải danh sách ``JobAttempt`` hợp lệ.
        """

        if not isinstance(job, Job):
            raise TypeError('job must be Job.')
        if not isinstance(attempts, list):
            raise TypeError('attempts must be list[JobAttempt].')
        for attempt in attempts:
            if not isinstance(attempt, JobAttempt):
                raise TypeError('attempt in attempts must be JobAttempt.')
        
        if job.status == JobStatus.COMPLETED:
            return RetryDecision(False, 'Job completed.')
        elif job.status == JobStatus.FAILED:
            return RetryDecision(False, 'The job has failed.')
        elif job.status == JobStatus.CANCELLED:
            return RetryDecision(False, 'The job has been cancelled.')

        if len(attempts) == 0:
            return RetryDecision(False, 'No attempts to determine.')


        for attempt in attempts:
            if attempt.status == AttemptStatus.PENDING:
                return RetryDecision(False, 'There is an attempt pending.')
            elif attempt.status == AttemptStatus.SUBMITTING:
                return RetryDecision(False, 'Result of submission not yet confirmed.')
            elif attempt.status == AttemptStatus.RUNNING:
                return RetryDecision(False, 'Executing...')
            elif attempt.status == AttemptStatus.UNKNOWN:
                return RetryDecision(False, 'Backend status undetermined.')


        latest_attempt = attempts[-1]
        if latest_attempt.status == AttemptStatus.COMPLETED:
            return RetryDecision(False, 'The job has been executed successfully.')
        elif latest_attempt.status == AttemptStatus.CANCELLED:
            return RetryDecision(False, 'No automatic retry.')
        if latest_attempt.status == AttemptStatus.INTERRUPTED:
            return RetryDecision(False, 'Waiting for reconciliation.')
        elif latest_attempt.status == AttemptStatus.FAILED:
            
            retry_count = max(0, len(attempts) - 1)

            if retry_count >= self.max_retries:
                return RetryDecision(False, 'Maximum number of retries reached.')
            
            return RetryDecision(True, 'Latest attempt failed. Retry is allowed.')
        
        return  RetryDecision(False, 'Latest attempt is not in a retryable state.')

class BackendSelectionPolicy:
    """Quy tắc chọn backend phù hợp cho lần thực thi tiếp theo."""

    def select_backend(
            self,
            eligible_backends: list[BackendType],
            previous_backend: BackendType | None = None,
            preferred_backend: BackendType | None = None,
        ) -> BackendSelectionDecision:
            """Chọn backend từ danh sách các backend đủ điều kiện.

            Args:
                eligible_backends: Danh sách backend đủ điều kiện.
                previous_backend: Backend đã dùng ở lần thực thi trước.
                preferred_backend: Backend được ưu tiên nếu có trong danh sách.

            Returns:
                Quyết định backend được chọn cùng lý do lựa chọn.

            Raises:
                TypeError: Nếu tham số không có kiểu dữ liệu hợp lệ.
                ValueError: Nếu danh sách chứa backend trùng lặp.
            """
            
            if not isinstance(eligible_backends, list):
                raise TypeError('eligible_backends must be list[BackendType].')
            for backend in eligible_backends:
                if not isinstance(backend, BackendType):
                    raise TypeError('backend in eligible_backends must be BackendType.')
            if previous_backend is not None and not isinstance(previous_backend, BackendType):
                raise TypeError('previous_backend must be BackendType.')
            if preferred_backend is not None and not isinstance(preferred_backend, BackendType):
                raise TypeError('preferred_backend must be BackendType.')    

            seen_backends = set()

            for backend in eligible_backends:
                if backend in seen_backends:
                    raise ValueError(f'Duplicate backend: {backend}.')
                seen_backends.add(backend)

            if preferred_backend in eligible_backends:
                return BackendSelectionDecision(preferred_backend, "Preferred backend selected.")
            
            alternatives = [
                backend
                for backend in eligible_backends
                if backend != previous_backend
            ]

            if alternatives:
                return BackendSelectionDecision(alternatives[0], "Fallback backend selected.")

            if previous_backend in eligible_backends:
                return BackendSelectionDecision(previous_backend, 'Previous backend selected.')

            return BackendSelectionDecision(None, "No eligible backend available.")
                    