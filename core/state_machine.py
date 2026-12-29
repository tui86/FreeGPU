"""Định nghĩa các chuyển trạng thái hợp lệ và kiểm tra chuyển trạng thái."""

from core.enums import JobStatus, AttemptStatus

JOB_TRANSITIONS = {
    JobStatus.CREATED: {
        JobStatus.VALIDATING,
        JobStatus.CANCELLED,
    },

    JobStatus.VALIDATING: {
        JobStatus.QUEUED,
        JobStatus.FAILED,
        JobStatus.CANCELLED,
    },

    JobStatus.QUEUED: {
        JobStatus.SUBMITTING,
        JobStatus.CANCELLED,
    },

    JobStatus.SUBMITTING: {
        JobStatus.RUNNING,
        JobStatus.UNKNOWN,
        JobStatus.FAILED,
        JobStatus.CANCELLED,
        JobStatus.RETRY_SCHEDULED
    },

    JobStatus.RUNNING: {
        JobStatus.COMPLETED,
        JobStatus.FAILED,
        JobStatus.INTERRUPTED,
        JobStatus.UNKNOWN,
        JobStatus.CANCELLED,
        JobStatus.RETRY_SCHEDULED,
    },

    JobStatus.UNKNOWN: {
        JobStatus.RUNNING,
        JobStatus.COMPLETED,
        JobStatus.FAILED,
        JobStatus.INTERRUPTED,
        JobStatus.CANCELLED,
    },

    JobStatus.INTERRUPTED: {
        JobStatus.QUEUED,
        JobStatus.FAILED,
        JobStatus.CANCELLED,
        JobStatus.RETRY_SCHEDULED,
    },

    JobStatus.RETRY_SCHEDULED: {
        JobStatus.FAILED,
        JobStatus.CANCELLED,
        JobStatus.QUEUED,
    },

    JobStatus.COMPLETED: {},

    JobStatus.FAILED: {},

    JobStatus.CANCELLED: {},
}

ATTEMPT_TRANSITIONS = {
    AttemptStatus.PENDING: {
        AttemptStatus.SUBMITTING,
        AttemptStatus.CANCELLED,
    },

    AttemptStatus.SUBMITTING: {
        AttemptStatus.RUNNING,
        AttemptStatus.UNKNOWN,
        AttemptStatus.FAILED,
        AttemptStatus.CANCELLED,
    },

    AttemptStatus.RUNNING: {
        AttemptStatus.COMPLETED,
        AttemptStatus.FAILED,
        AttemptStatus.INTERRUPTED,
        AttemptStatus.UNKNOWN,
        AttemptStatus.CANCELLED,
    },

    AttemptStatus.UNKNOWN: {
        AttemptStatus.RUNNING,
        AttemptStatus.COMPLETED,
        AttemptStatus.FAILED,
        AttemptStatus.INTERRUPTED,
        AttemptStatus.CANCELLED,
    },

    AttemptStatus.COMPLETED: {},

    AttemptStatus.FAILED: {},

    AttemptStatus.INTERRUPTED: {},

    AttemptStatus.CANCELLED: {},
}

def can_transition(current_status, new_status, transitions):
    '''Checks if a transition from current_status to new_status is valid according to the provided transitions dictionary.
    Args:
        current_status (Enum): The current status of the job or attempt.
        new_status (Enum): The desired new status to transition to.
        transitions (dict): A dictionary defining valid transitions for each status.
    Returns:
        bool: True if the transition is valid, False otherwise.'''
    if not isinstance(current_status, type(new_status)):
        return False

    return new_status in transitions.get(current_status, set())
