import pytest

@pytest.mark.asyncio
async def test_full_user_flow(async_client):
    """Test full user flow from registration to resource CRUD"""
    # Register user
    register_response = await async_client.post(
        "/api/v1/auth/register",
        json={"username": "testuser", "password": "password123", "role": "user"}
    )
    assert register_response.status_code == 201
    
    # Login user
    login_response = await async_client.post(
        "/api/v1/auth/login",
        json={"username": "testuser", "password": "password123"}
    )
    assert login_response.status_code == 200
    access_token = login_response.json()["access_token"]

    headers = {"Authorization": f"Bearer {access_token}"}

    # Create Tournament
    create_tournament_response = await async_client.post(
        "/api/v1/tournaments",
        headers=headers,
        json={"name": "Championship", "date": "2023-12-25", "location": "Stadium"}
    )
    assert create_tournament_response.status_code == 201

    tournament_id = create_tournament_response.json()["id"]

    # List Tournaments
    list_tournaments_response = await async_client.get("/api/v1/tournaments", headers=headers)
    assert list_tournaments_response.status_code == 200
    
    # Update Tournament
    update_tournament_response = await async_client.put(
        f"/api/v1/tournaments/{tournament_id}",
        headers=headers,
        json={"name": "Updated Championship", "date": "2023-12-26", "location": "Updated Stadium"}
    )
    assert update_tournament_response.status_code == 200

    # Delete Tournament
    delete_tournament_response = await async_client.delete(f"/api/v1/tournaments/{tournament_id}", headers=headers)
    assert delete_tournament_response.status_code == 204