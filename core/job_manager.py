"""Quản lý job, attempt và các sự kiện tương ứng trong cơ sở dữ liệu."""

from backends.schemas import BackendType
from database.models import Job, JobAttempt, JobEvent
from database.connection import get_session
from core.enums import JobStatus, AttemptStatus
from core.state_machine import JOB_TRANSITIONS, ATTEMPT_TRANSITIONS, can_transition
from sqlalchemy import select
from datetime import datetime, timezone
import uuid

class JobManager:
    """Cung cấp các thao tác tạo, truy vấn và chuyển trạng thái job."""

    def __init__(self):
        """Khởi tạo JobManager.

        Args:
            Không có.

        Returns:
            None.
        """
        pass
    
    def create_job(self, name: str, task_type: str, config_path: str):
        '''Creates a new job with the given name, task type, and config path. The job is initialized with a CREATED status.
        Args:
            name (str): The name of the job.
            task_type (str): The type of task the job is associated with.
            config_path (str): The path to the configuration file for the job.
        Returns:
            Job: The newly created job object.'''
        id = str(uuid.uuid4())
        new_job = Job(id=id, name=name, task_type=task_type, status=JobStatus.CREATED, config_path=config_path)
        with get_session() as session:
            session.add(new_job)
        print("New job have been created")
        return new_job

    def get_job(self, id:str):
        '''Retrieves a job by its ID.
        Args:
            id (str): The ID of the job to retrieve.
        Returns:
            Job: The job object if found, otherwise None.'''
        with get_session() as session:
            stmt = select(Job).where(Job.id == id)
            job = session.scalar(stmt)
        return job

    def get_all_jobs(self):
        '''Retrieves all jobs from the database.

        Args:
            Không có.

        Returns:
            List[Job]: A list of all job objects.'''
        with get_session() as session:
            stmt = select(Job)
            jobs = session.scalars(stmt).all()

        return jobs

    def delete_job(self, id: str):
        '''Deletes a job by its ID.
        Args:
            id (str): The ID of the job to delete.
        Returns:
            bool: True if the job was deleted successfully, False if the job was not found.'''
        with get_session() as session:
            job = session.get(Job, id)
            if job:
                session.delete(job)
                print(f"Job {id} deleted successfully.")
                return True
            else:
                print(f"Job {id} not found.")
                return False


    def get_job_attempts(self, job_id: str):
        '''Retrieves all attempts associated with a specific job.
        Args:
            job_id (str): The ID of the job for which to retrieve attempts.
        Returns:
            List[JobAttempt]: A list of all attempt objects associated with the specified job.'''
        with get_session() as session:
            stmt = select(JobAttempt).where(JobAttempt.job_id == job_id)
            attempts = session.scalars(stmt).all()

        return attempts

    def add_event(self, job_id: str, event_type: str, message: str = None):
        '''Adds an event to a specific job.
        Args:
            job_id (str): The ID of the job to which the event will be added.
            event_type (str): The type of event to add.
            message (str, optional): An optional message describing the event. Defaults to None.
        Returns:
            JobEvent: The newly created event object.'''
        id = str(uuid.uuid4())
        timestamp = datetime.now(timezone.utc)
        with get_session() as session:
            new_event = JobEvent(id=id, job_id=job_id, event_type=event_type, message=message, created_at=timestamp)
            session.add(new_event)
        return new_event

    def get_job_events(self, job_id: str):
        '''Retrieves all events associated with a specific job.
        Args:
            job_id (str): The ID of the job for which to retrieve events.
        Returns:
            List[JobEvent]: A list of all event objects associated with the specified job.'''
        with get_session() as session:
            stmt = select(JobEvent).where(JobEvent.job_id == job_id)
            events = session.scalars(stmt).all()

        return events

    def transition_job(self, job_id: str, new_status: JobStatus, event_type: str, message: str = None):
        '''Transitions a job to a new status if the transition is valid according to the defined state machine.
        Args:
            job_id (str): The ID of the job to transition.
            new_status (JobStatus): The new status to transition the job to.
            event_type (str): The type of event to log for this transition.
            message (str, optional): An optional message describing the transition. Defaults to None.
        Returns:
            bool: True if the transition was successful, False if the transition was invalid or the job was not found.'''
        with get_session() as session:
            job = session.get(Job, job_id)
            current_status = JobStatus(job.status) if job else None
            if job and can_transition(current_status, new_status, JOB_TRANSITIONS):
                job.status = new_status
                print(f"Job {job_id} transitioned to {new_status}.")
                id = str(uuid.uuid4())
                timestamp = datetime.now(timezone.utc)
                new_event = JobEvent(id=id, job_id=job_id, event_type=event_type, message=message, created_at=timestamp)
                session.add(new_event)
                return True
            elif not job:
                print(f"Job {job_id} not found.")
                return False
            else:
                print(f"Invalid transition from {job.status if job else 'N/A'} to {new_status} for job {job_id}.")
                return False

    def transition_attempt(self, job_id: str, attempt_id: str, new_status: AttemptStatus, event_type: str, message: str = None):
        '''Transitions an attempt to a new status if the transition is valid according to the defined state machine.
        Args:
            job_id (str): The ID of the job associated with the attempt.
            attempt_id (str): The ID of the attempt to transition.
            new_status (AttemptStatus): The new status to transition the attempt to.
            event_type (str): The type of event to log for this transition.
            message (str, optional): An optional message describing the transition. Defaults to None.
        Returns:
            bool: True if the transition was successful, False if the transition was invalid or the attempt was not found.'''
        with get_session() as session:
            attempt = session.scalar(select(JobAttempt).where(JobAttempt.id == attempt_id, JobAttempt.job_id == job_id))
            current_status = AttemptStatus(attempt.status) if attempt else None
            if attempt and can_transition(current_status, new_status, ATTEMPT_TRANSITIONS):
                if attempt.status == AttemptStatus.SUBMITTING and new_status == AttemptStatus.RUNNING:
                    attempt.started_at = datetime.now(timezone.utc)
                elif new_status in {
                    AttemptStatus.COMPLETED,
                    AttemptStatus.FAILED,
                    AttemptStatus.INTERRUPTED,
                    AttemptStatus.CANCELLED,
                }:
                    attempt.ended_at = datetime.now(timezone.utc)
                attempt.status = new_status
                print(f"Attempt {attempt_id} transitioned to {new_status}.")
                id = str(uuid.uuid4())
                timestamp = datetime.now(timezone.utc)
                new_event = JobEvent(id=id, job_id=job_id, event_type=event_type, message=message, created_at=timestamp)
                session.add(new_event)
                return True
            else:
                print(f"Invalid transition from {attempt.status if attempt else 'N/A'} to {new_status} for attempt {attempt_id}.")
                return False

    def start_attempt(self, job_id: str, backend: str, session_id: str, event_type: str, message: str = None):
        '''Starts a new attempt for a job if the job is in QUEUED status and there are no active attempts.
        Args:
            job_id (str): The ID of the job for which to start a new attempt.
            backend (str): The backend resource for the attempt.
            session_id (str): The session ID provided by the backend or management system.
            event_type (str): The type of event to log for this attempt creation.
            message (str, optional): An optional message describing the attempt creation. Defaults to None.
        Returns:
            JobAttempt: The newly created attempt object if successful, otherwise False.'''
        id = str(uuid.uuid4())
        with get_session() as session:
            job = session.get(Job, job_id)
            if not job:
                print("Invalid job transition.")
                return False
            elif job.status != JobStatus.QUEUED:
                print("Job is not in QUEUED status.")
                return False
            elif session.scalar(select(JobAttempt).where(JobAttempt.job_id == job_id, JobAttempt.status.in_({AttemptStatus.PENDING, AttemptStatus.SUBMITTING, AttemptStatus.RUNNING, AttemptStatus.UNKNOWN}))):
                print("There is already an active attempt for this job.")
                return False
            new_attempt = JobAttempt(id=id, job_id=job_id, backend=backend, session_id=session_id, status=AttemptStatus.PENDING, started_at=None, ended_at=None)
            session.add(new_attempt)
            id = str(uuid.uuid4())
            timestamp = datetime.now(timezone.utc)
            new_event = JobEvent(id=id, job_id=job_id, event_type=event_type, message=message, created_at=timestamp)
            session.add(new_event)
        return new_attempt


    def finish_attempt(self, job_id: str, attempt_id: str, new_status: AttemptStatus, event_type: str, message: str = None):
        '''Transitions an attempt to a final status (COMPLETED, FAILED, INTERRUPTED, CANCELLED) if the transition is valid according to the defined state machine.
        Args:
            job_id (str): The ID of the job associated with the attempt.
            attempt_id (str): The ID of the attempt to transition.
            new_status (AttemptStatus): The final status to transition the attempt to.
            event_type (str): The type of event to log for this transition.
            message (str, optional): An optional message describing the transition. Defaults to None.
        Returns:
            JobAttempt: The updated attempt object if the transition was successful, otherwise False.'''
        with get_session() as session:
            attempt = session.scalar(select(JobAttempt).where(JobAttempt.id == attempt_id, JobAttempt.job_id == job_id))
            current_status = AttemptStatus(attempt.status) if attempt else None
            if attempt and new_status in {
                AttemptStatus.COMPLETED,
                AttemptStatus.FAILED,
                AttemptStatus.INTERRUPTED,
                AttemptStatus.CANCELLED,
            } and can_transition(current_status, new_status, ATTEMPT_TRANSITIONS):
                attempt.status = new_status
                attempt.ended_at = datetime.now(timezone.utc)
                id = str(uuid.uuid4())
                timestamp = datetime.now(timezone.utc)
                new_event = JobEvent(id=id, job_id=job_id, event_type=event_type, message=message, created_at=timestamp)
                session.add(new_event)
                return attempt
            else:
                print("Can not find attempt")
                return False

    def prepare_attempt(
        self,
        job_id: str,
        backend: BackendType,
        event_type: str,
        message: str | None = None,
    ) -> JobAttempt | None:
        with get_session() as session:
            job = session.get(Job, job_id)
            if not job:
                return None

            if job.status != JobStatus.QUEUED:
                return None

            attempts = session.scalars(
                select(JobAttempt).where(JobAttempt.job_id == job_id)
            ).all()

            active_statuses = {
                AttemptStatus.PENDING,
                AttemptStatus.SUBMITTING,
                AttemptStatus.RUNNING,
                AttemptStatus.UNKNOWN,
            }

            if any(attempt.status in active_statuses for attempt in attempts):
                return None

            if not can_transition(
                JobStatus(job.status),
                JobStatus.SUBMITTING,
                JOB_TRANSITIONS,
            ):
                return None

            if not can_transition(
                AttemptStatus.PENDING,
                AttemptStatus.SUBMITTING,
                ATTEMPT_TRANSITIONS,
            ):
                return None

            new_attempt = JobAttempt(
                id=str(uuid.uuid4()),
                job_id=job_id,
                backend=backend,
                session_id=None,
                status=AttemptStatus.PENDING,
                started_at=None,
                ended_at=None,
            )

            session.add(new_attempt)
            new_attempt.status = AttemptStatus.SUBMITTING

            job.status = JobStatus.SUBMITTING

            attempt_event = JobEvent(
                id=str(uuid.uuid4()),
                job_id=job_id,
                event_type="ATTEMPT_SUBMITTING",
                message=message,
            )

            job_event = JobEvent(
                id=str(uuid.uuid4()),
                job_id=job_id,
                event_type=event_type,
                message=message,
            )

            session.add_all([attempt_event, job_event])

        return new_attempt