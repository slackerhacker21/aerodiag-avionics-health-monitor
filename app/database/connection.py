"""Database configuration for AeroDiag."""

from collections.abc import Generator

from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase, Session, sessionmaker


DATABASE_URL = "sqlite:///./aerodiag.db"


engine = create_engine(
    DATABASE_URL,
    connect_args={"check_same_thread": False},
)


SessionLocal = sessionmaker(
    bind=engine,
    autoflush=False,
    autocommit=False,
)


class Base(DeclarativeBase):
    """Base class for SQLAlchemy database models."""


def get_database_session() -> Generator[Session, None, None]:
    """Provide a database session and close it after use."""

    database = SessionLocal()

    try:
        yield database
    finally:
        database.close()