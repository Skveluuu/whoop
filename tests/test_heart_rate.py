"""Tests for heart rate functionality."""

import pytest
from datetime import datetime
from fastapi.testclient import TestClient

from app.main import app
from app.models import HeartRateReadingCreate


client = TestClient(app)


class TestHeartRateAPI:
    """Test heart rate API endpoints."""
    
    def test_health_check(self):
        """Test health check endpoint."""
        response = client.get("/health")
        assert response.status_code == 200
        data = response.json()
        assert data["status"] == "healthy"
        assert "version" in data
    
    def test_create_reading(self):
        """Test creating a heart rate reading."""
        reading_data = {
            "bpm": 75,
            "device_id": "test_device"
        }
        response = client.post("/api/readings", json=reading_data)
        assert response.status_code == 200
        data = response.json()
        assert data["bpm"] == 75
        assert "timestamp" in data
    
    def test_create_reading_invalid_bpm(self):
        """Test creating reading with invalid BPM."""
        reading_data = {
            "bpm": 300  # Too high
        }
        response = client.post("/api/readings", json=reading_data)
        assert response.status_code == 422
    
    def test_get_readings(self):
        """Test getting heart rate readings."""
        # First create a reading
        reading_data = {"bpm": 80}
        client.post("/api/readings", json=reading_data)
        
        # Then get readings
        response = client.get("/api/readings")
        assert response.status_code == 200
        data = response.json()
        assert "readings" in data
        assert "count" in data
        assert data["count"] >= 1
    
    def test_get_readings_with_limit(self):
        """Test getting readings with limit."""
        response = client.get("/api/readings?limit=5")
        assert response.status_code == 200
        data = response.json()
        assert len(data["readings"]) <= 5
    
    def test_get_stats(self):
        """Test getting heart rate statistics."""
        response = client.get("/api/stats")
        assert response.status_code == 200
        data = response.json()
        assert "count" in data
        assert "average" in data
        assert "min" in data
        assert "max" in data
    
    def test_clear_readings(self):
        """Test clearing all readings."""
        response = client.delete("/api/readings")
        assert response.status_code == 200
        data = response.json()
        assert data["status"] == "success"
    
    def test_frontend_page(self):
        """Test that frontend page loads."""
        response = client.get("/")
        assert response.status_code == 200
        assert "text/html" in response.headers["content-type"]


class TestHeartRateModels:
    """Test heart rate data models."""
    
    def test_heart_rate_reading_create(self):
        """Test creating HeartRateReadingCreate model."""
        data = HeartRateReadingCreate(bpm=75, device_id="test")
        assert data.bpm == 75
        assert data.device_id == "test"
    
    def test_heart_rate_reading_create_validation(self):
        """Test validation of HeartRateReadingCreate."""
        with pytest.raises(ValueError):
            HeartRateReadingCreate(bpm=300)  # Too high
        
        with pytest.raises(ValueError):
            HeartRateReadingCreate(bpm=20)   # Too low
