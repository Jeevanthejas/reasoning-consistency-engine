"""Pytest configuration and fixtures."""

import pytest
import asyncio
import redis
from src.config import settings

@pytest.fixture(scope="session")
def event_loop():
    """Create event loop for async tests."""
    loop = asyncio.get_event_loop_policy().new_event_loop()
    yield loop
    loop.close()

@pytest.fixture
def redis_client():
    """Provide Redis client for tests."""
    client = redis.Redis(
        host=settings.REDIS_HOST,
        port=settings.REDIS_PORT,
        db=settings.REDIS_DB
    )
    client.flushdb()
    yield client
    client.flushdb()
