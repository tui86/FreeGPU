"""Định nghĩa base declarative dùng chung cho các model SQLAlchemy."""

from sqlalchemy.orm import DeclarativeBase

class Base(DeclarativeBase):
    '''Base class for all SQLAlchemy models.'''
    pass