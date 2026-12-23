"""Khởi tạo schema cơ sở dữ liệu từ các model SQLAlchemy."""

from database.base import Base
from database.connection import engine
from database import models


def init_db():
    """Tạo các bảng chưa tồn tại trong cơ sở dữ liệu.

    Args:
        Không có.

    Returns:
        None.
    """
    Base.metadata.create_all(bind=engine)
    print("Database initialized successfully!")

if __name__ == "__main__":
    init_db()
