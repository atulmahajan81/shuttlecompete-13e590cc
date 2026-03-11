import pytest

@pytest.mark.asyncio
async def test_pagination_on_tournaments(async_client, auth_headers):
    """Test pagination parameters on tournament listing"""
    # Create multiple tournaments
    for i in range(15):
        await async_client.post("/api/v1/tournaments", headers=auth_headers, json={"name": f"Tournament {i}", "date": "2023-12-25", "location": "Location {i}"})

    # Test pagination
    response = await async_client.get("/api/v1/tournaments?page=1&limit=10", headers=auth_headers)
    assert response.status_code == 200
    assert len(response.json()["tournaments"]) == 10

    response = await async_client.get("/api/v1/tournaments?page=2&limit=10", headers=auth_headers)
    assert response.status_code == 200
    assert len(response.json()["tournaments"]) == 5