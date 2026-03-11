import pytest

@pytest.mark.asyncio
async def test_user_crud(async_client, test_db):
    """Test user creation, retrieval, update, and deletion"""
    # Create User
    response = await async_client.post("/api/v1/auth/register", json={"username": "testuser", "password": "password123", "role": "user"})
    assert response.status_code == 201
    user_id = response.json()["id"]

    # Get User
    response = await async_client.get(f"/api/v1/users/{user_id}")
    assert response.status_code == 200
    assert response.json()["username"] == "testuser"

    # Update User
    response = await async_client.put(f"/api/v1/users/{user_id}", json={"username": "updateduser"})
    assert response.status_code == 200
    assert response.json()["username"] == "updateduser"

    # Delete User
    response = await async_client.delete(f"/api/v1/users/{user_id}")
    assert response.status_code == 204

    # Ensure User is deleted
    response = await async_client.get(f"/api/v1/users/{user_id}")
    assert response.status_code == 404