"""Test configuration module."""

import pytest
from src.config import settings, validate_config

def test_config_loaded():
    """Test that configuration loads successfully."""
    assert settings is not None

def test_redis_config():
    """Test Redis configuration."""
    assert settings.REDIS_HOST == "localhost"
    assert settings.REDIS_PORT == 6379

def test_ensemble_config():
    """Test ensemble configuration."""
    assert settings.NUM_PARALLEL_ATTEMPTS == 8
    assert settings.TEMPERATURE_MIN == 0.5
    assert settings.TEMPERATURE_MAX == 1.2

def test_validate_config():
    """Test configuration validation."""
    validate_config()
