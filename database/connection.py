"""Tạo engine SQLite và cung cấp context manager cho session."""

from sqlalchemy import create_engine, event
from sqlalchemy.orm import sessionmaker
from contextlib import contextmanager

DATABASE_URL = "sqlite:///freeGPU.db"

engine = create_engine(
    DATABASE_URL,
    connect_args={"check_same_thread": False}
)

SessionLocal = sessionmaker(bind=engine,
                            autoflush=False,
                            expire_on_commit=False)

@event.listens_for(engine, "connect")
def enable_foreign_keys(dbapi_connection, connection_record):
    """Bật ràng buộc khóa ngoại cho mỗi kết nối SQLite.

    Args:
        dbapi_connection: Kết nối DBAPI được SQLAlchemy tạo.
        connection_record: Bản ghi kết nối do SQLAlchemy cung cấp.

    Returns:
        None.
    """
    cursor = dbapi_connection.cursor()
    cursor.execute("PRAGMA foreign_keys=ON")
    cursor.close() 

@contextmanager
def get_session():
    """Cung cấp session SQLAlchemy trong một phạm vi giao dịch.

    Args:
        Không có.

    Yields:
        Session: Session dùng để thao tác với cơ sở dữ liệu.

    Returns:
        Iterator[Session]: Context manager bao gồm commit, rollback và close.
    """
    session = SessionLocal()
    try:
        yield session
        session.commit()
    except Exception:
        session.rollback()
        raise
    finally:
        session.close()