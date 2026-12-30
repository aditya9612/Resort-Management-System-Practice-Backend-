import os

import pytest
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool
from fastapi.testclient import TestClient


os.environ.setdefault("APP_NAME", "Resort Audit Test")
os.environ.setdefault("DATABASE_HOST", "127.0.0.1")
os.environ.setdefault("DATABASE_PORT", "3306")
os.environ.setdefault("DATABASE_USER", "audit")
os.environ.setdefault("DATABASE_PASSWORD", "audit")
os.environ.setdefault("DATABASE_NAME", "audit")
os.environ.setdefault("SECRET_KEY", "audit-test-secret-key-with-more-than-32-characters")

from app.database import connection
from app.database.connection import Base
import app.models  # noqa: F401
from app.main import app


@pytest.fixture()
def client():
    engine = create_engine(
        "sqlite://",
        connect_args={"check_same_thread": False},
        poolclass=StaticPool,
    )
    TestingSessionLocal = sessionmaker(
        autocommit=False,
        autoflush=False,
        bind=engine,
    )
    Base.metadata.create_all(bind=engine)
    connection.SessionLocal = TestingSessionLocal

    with TestClient(app) as test_client:
        yield test_client

    Base.metadata.drop_all(bind=engine)
    engine.dispose()
