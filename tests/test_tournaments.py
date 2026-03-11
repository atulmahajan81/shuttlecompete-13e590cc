import pytest

@pytest.mark.asyncio
async def test_create_tournament(async_client, auth_headers):
    """Test tournament creation with valid data"""
    response = await async_client.post(
        "/api/v1/tournaments",
        headers=auth_headers,
        json={"name": "Championship", "date": "2023-12-25", "location": "Stadium"}
    )
    assert response.status_code == 201
    assert "id" in response.json()

@pytest.mark.asyncio
async def test_list_tournaments(async_client, auth_headers):
    """Test listing all tournaments"""
    response = await async_client.get("/api/v1/tournaments", headers=auth_headers)
    assert response.status_code == 200
    assert isinstance(response.json()["tournaments"], list)

@pytest.mark.asyncio
async def test_update_tournament(async_client, auth_headers):
    """Test updating a tournament details"""
    # Create a tournament first
    create_response = await async_client.post(
        "/api/v1/tournaments",
        headers=auth_headers,
        json={"name": "Championship", "date": "2023-12-25", "location": "Stadium"}
    )
    tournament_id = create_response.json()["id"]

    # Update the tournament
    update_response = await async_client.put(
        f"/api/v1/tournaments/{tournament_id}",
        headers=auth_headers,
        json={"name": "Updated Championship", "date": "2023-12-26", "location": "Updated Stadium"}
    )
    assert update_response.status_code == 200
    assert update_response.json()["name"] == "Updated Championship"