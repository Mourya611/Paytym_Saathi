"""Database engine and session management stub."""

from collections.abc import Generator
from sqlalchemy.orm import DeclarativeBase, Session


class Base(DeclarativeBase):
    """SQLAlchemy declarative base for Paytm Saathi models."""


def get_db() -> Generator[Session, None, None]:
    """Yield a database session (to be implemented)."""
    raise NotImplementedError("Database session initialization is not implemented yet.")
