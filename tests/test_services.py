import pytest
from unittest.mock import AsyncMock
from backend.services.user_service import register_user

@pytest.mark.asyncio
async def test_register_user_service(mocker):
    """Test register user service logic"""
    mocker.patch('backend.services.user_service.create_user', return_value=AsyncMock(id="user_id"))
    user_data = {"username": "testuser", "password": "password123", "role": "user"}
    user = await register_user(user_data)
    assert user.id == "user_id"

@pytest.mark.asyncio
async def test_register_user_service_existing_user(mocker):
    """Test register user service for existing user scenario"""
    mock_create_user = mocker.patch('backend.services.user_service.create_user', side_effect=Exception("User already exists"))
    user_data = {"username": "existinguser", "password": "password123", "role": "user"}
    with pytest.raises(Exception) as e:
        await register_user(user_data)
    assert str(e.value) == "User already exists"
    mock_create_user.assert_called_once()