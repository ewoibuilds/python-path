"""Tests run against a throwaway PostgreSQL, never the real database."""

import os

import psycopg
import pytest
from fastapi.testclient import TestClient

TEST_URL = os.environ.get("TEST_DATABASE_URL")

if not TEST_URL:
    pytest.exit("Set TEST_DATABASE_URL to a throwaway PostgreSQL (see README).", returncode=2)
if TEST_URL == os.environ.get("DATABASE_URL"):
    pytest.exit("TEST_DATABASE_URL must not be your real DATABASE_URL: tests delete data.", returncode=2)

os.environ["DATABASE_URL"] = TEST_URL

from api.db import migrate  # noqa: E402
from api.main import app  # noqa: E402


@pytest.fixture(scope="session", autouse=True)
def schema():
    migrate(TEST_URL)


@pytest.fixture
def client():
    with psycopg.connect(TEST_URL) as conn:
        conn.execute("TRUNCATE expenses RESTART IDENTITY")
    with TestClient(app) as c:
        yield c
