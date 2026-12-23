"""Định nghĩa các model SQLAlchemy cho job, attempt và event."""

from sqlalchemy import ForeignKey, String, Text, DateTime
from sqlalchemy.orm import Mapped, mapped_column, relationship
from datetime import datetime, timezone
from typing import List
from database.base import Base

# Trường	Kiểu dữ liệu đề xuất	Tác dụng
# id	String / UUID	Định danh duy nhất của Job.
# name	String	Tên do người dùng đặt để dễ nhận biết công việc.
# task_type	String / Enum	Phân loại công việc cần thực hiện.
# status	String / Enum	Trạng thái hiện tại của Job.
# config_path	String	Đường dẫn đến file cấu hình mô tả cách thực hiện Job.
# created_at	DateTime	Thời điểm Job được tạo.
# updated_at	DateTime	Thời điểm thông tin Job được cập nhật gần nhất.

# Giá trị	Ý nghĩa
# TRAINING	Huấn luyện mô hình
# FINE_TUNING	Fine-tuning mô hình
# INFERENCE	Suy luận bằng mô hình
# DATA_PROCESSING	Xử lý dữ liệu
# EMBEDDING	Sinh vector embedding

# Status
# CREATED: Job đã được tạo nhưng chưa được xử lý.
# VALIDATING: Job đang được kiểm tra tính hợp lệ của dữ liệu và cấu hình.
# QUEUED: Job đang chờ để được xử lý.
# SUBMITTING: Job đang được gửi đến backend để thực hiện.
# RUNNING: Job đang được thực hiện trên backend.
# INTERRUPTED: Job đã bị gián đoạn trong quá trình thực hiện.
# COMPLETED: Job đã hoàn thành thành công.
# FAILED: Job đã thất bại trong quá trình thực hiện.
# CANCELLED: Job đã bị hủy bỏ trước khi hoàn thành.

class Job(Base):
    '''Represents a job in the system, including its metadata, status, and relationships to attempts and events.'''
    __tablename__ = 'jobs'
    id: Mapped[str] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(100), nullable=False)
    task_type: Mapped[str] = mapped_column(String(100), nullable=False)
    status: Mapped[str] = mapped_column(String(100), nullable=False)
    config_path: Mapped[str] = mapped_column(String(200), nullable=False)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default = lambda: datetime.now(timezone.utc))
    updated_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default = lambda: datetime.now(timezone.utc), onupdate=lambda: datetime.now(timezone.utc))

    attempts: Mapped[List['JobAttempt']] = relationship(back_populates='job', cascade='all, delete-orphan')
    events: Mapped[List['JobEvent']] = relationship(back_populates='job', cascade='all, delete-orphan')

# Trường	Kiểu dữ liệu đề xuất	Tác dụng
# id	Integer / UUID	Định danh duy nhất của lần thực thi.
# job_id	UUID / String	Liên kết Attempt với Job tương ứng.
# backend	String / Enum	Nguồn tài nguyên thực hiện Job.
# session_id	String / Nullable	Định danh phiên thực thi do backend cung cấp hoặc hệ thống quản lý.
# status	String / Enum	Trạng thái của lần thực thi này.
# started_at	DateTime / Nullable	Thời điểm bắt đầu thực thi.
# ended_at	DateTime / Nullable	Thời điểm kết thúc thực thi.
class JobAttempt(Base):
    '''Represents an attempt to execute a job, including its status, backend information, and timestamps.'''
    __tablename__ = 'job_attempts'
    id: Mapped[str] = mapped_column(primary_key=True)
    job_id: Mapped[str] = mapped_column(ForeignKey('jobs.id'), nullable=False)
    backend: Mapped[str] = mapped_column(String(100), nullable=False)
    session_id: Mapped[str | None] = mapped_column(String(255), default = None, nullable=True)
    status: Mapped[str] = mapped_column(String(100), nullable=False)
    started_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True), default = None, nullable = True)
    ended_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True), default = None, nullable = True)
    job: Mapped['Job'] = relationship(back_populates='attempts')

# Trường	Kiểu dữ liệu đề xuất	Tác dụng
# id	Integer / UUID	Định danh duy nhất của sự kiện.
# job_id	UUID / String	Liên kết sự kiện với Job tương ứng.
# event_type	String / Enum	Phân loại sự kiện.
# message	Text	Nội dung mô tả sự kiện.
# created_at	DateTime	Thời điểm sự kiện xảy ra hoặc được ghi nhận.

# Event Type	Ý nghĩa
# JOB_CREATED	Job được tạo
# VALIDATION_STARTED	Bắt đầu kiểm tra đầu vào
# VALIDATION_SUCCESS	Kiểm tra thành công
# VALIDATION_FAILED	Kiểm tra thất bại
# JOB_QUEUED	Job được đưa vào hàng đợi
# EXECUTION_STARTED	Bắt đầu thực thi
# CHECKPOINT_SAVED	Đã lưu checkpoint
# RUNTIME_INTERRUPTED	Runtime bị gián đoạn
# JOB_COMPLETED	Job hoàn thành
# JOB_FAILED	Job thất bại
# JOB_CANCELLED	Job bị hủy

class JobEvent(Base):
    '''Represents an event related to a job, including its type, message, and timestamp.'''
    __tablename__ = 'job_events'
    id: Mapped[str] = mapped_column(primary_key=True)
    job_id: Mapped[str] = mapped_column(ForeignKey('jobs.id'), nullable=False)
    event_type: Mapped[str] = mapped_column(String(100), nullable=False)
    message: Mapped[str] = mapped_column(Text, nullable=True)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default = lambda: datetime.now(timezone.utc))
    job: Mapped['Job'] = relationship(back_populates='events')