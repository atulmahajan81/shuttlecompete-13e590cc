import pytest

@pytest.mark.asyncio
async def test_user_registration(async_client):
    """Test user registration with valid data"""
    response = await async_client.post("/api/v1/auth/register", json={"username": "testuser", "password": "password123", "role": "user"})
    assert response.status_code == 201
    assert "id" in response.json()

@pytest.mark.asyncio
async def test_user_registration_missing_fields(async_client):
    """Test user registration with missing fields"""
    response = await async_client.post("/api/v1/auth/register", json={"username": "testuser"})
    assert response.status_code == 422

@pytest.mark.asyncio
async def test_user_login(async_client, test_db):
    """Test user login with valid credentials"""
    await async_client.post("/api/v1/auth/register", json={"username": "testuser", "password": "password123", "role": "user"})
    response = await async_client.post("/api/v1/auth/login", json={"username": "testuser", "password": "password123"})
    assert response.status_code == 200
    assert "access_token" in response.json()

@pytest.mark.asyncio
async def test_user_login_invalid_credentials(async_client):
    """Test user login with invalid credentials"""
    response = await async_client.post("/api/v1/auth/login", json={"username": "wronguser", "password": "wrongpassword"})
    assert response.status_code == 401

@pytest.mark.asyncio
async def test_token_refresh(async_client, auth_headers):
    """Test token refresh with valid refresh token"""
    response = await async_client.post("/api/v1/auth/refresh", headers=auth_headers, json={"refresh_token": "valid_refresh_token"})
    assert response.status_code == 200
    assert "access_token" in response.json()

@pytest.mark.asyncio
async def test_logout(async_client, auth_headers):
    """Test user logout"""
    response = await async_client.post("/api/v1/auth/logout", headers=auth_headers)
    assert response.status_code == 200
    assert response.json()["message"] == "Successfully logged out"