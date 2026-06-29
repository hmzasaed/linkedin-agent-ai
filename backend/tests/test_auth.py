"""
Test authentication endpoints
"""
import pytest
from fastapi.testclient import TestClient


def test_health_check(client):
    """Test health check endpoint"""
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "healthy"


def test_root_endpoint(client):
    """Test root endpoint"""
    response = client.get("/")
    assert response.status_code == 200
    data = response.json()
    assert data["name"] == "LinkedMind AI"


@pytest.mark.asyncio
async def test_linkedin_auth_url(client):
    """Test getting LinkedIn auth URL"""
    response = client.get("/api/auth/linkedin-auth-url")
    assert response.status_code == 200
    data = response.json()
    assert "auth_url" in data
    assert "linkedin.com" in data["auth_url"]
