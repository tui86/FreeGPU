"""Điều phối vòng đời job và attempt."""

from backends.manager import BackendManager
from backends.schemas import BackendType, SubmissionResult
from core.job_manager import JobManager
from core.lifecycle.policies import BackendSelectionDecision, BackendSelectionPolicy, RetryDecision, RetryPolicy
from core.lifecycle.validator import Validator
from core.orchestration.result import OrchestrationResult
from database.models import Job, JobAttempt


class Orchestrator:
    def __init__(
    self,
    job_manager: JobManager,
    backend_manager: BackendManager,
    validator: Validator,
    retry_policy: RetryPolicy,
    backend_selection_policy: BackendSelectionPolicy,
    enabled_backends: list[BackendType],
    preferred_backend: BackendType | None = None,
):
        if not enabled_backends:
            raise ValueError("enabled_backends must not be empty.")

        if len(enabled_backends) != len(set(enabled_backends)):
            raise ValueError("enabled_backends must not contain duplicates.")

        self.job_manager = job_manager
        self.backend_manager = backend_manager
        self.validator = validator
        self.retry_policy = retry_policy
        self.backend_selection_policy = backend_selection_policy

        self.enabled_backends = list(enabled_backends)
        self.preferred_backend = preferred_backend

    def _evaluate_retry(
        self,
        job: Job,
        attempts: list[JobAttempt],
    ) -> RetryDecision:
        ...

    def _select_backend(
        self,
        eligible_backends: list[BackendType],
        previous_backend: BackendType | None,
        preferred_backend: BackendType | None,
    ) -> BackendSelectionDecision:
        ...

    def _submit_attempt(
        self,
        job: Job,
        backend: BackendType,
    ) -> SubmissionResult:
        ...

    def _handle_submission_result(
        self,
        job: Job,
        attempt: JobAttempt,
        result: SubmissionResult,
    ) -> None:
        ...

    def orchestrate(self, job_id: int) -> OrchestrationResult:
        ...
