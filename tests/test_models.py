import pytest
from sqlalchemy.exc import IntegrityError
from backend.models import User, Tournament, Match, Score

@pytest.mark.asyncio
async def test_user_model_constraints(test_db):
    """Test user model constraints"""
    async with test_db() as session:
        user = User(username="testuser", password_hash="hashed_password", role="user")
        session.add(user)
        await session.commit()

        # Attempt to add a user with the same username (should fail)
        duplicate_user = User(username="testuser", password_hash="another_hash", role="user")
        session.add(duplicate_user)
        with pytest.raises(IntegrityError):
            await session.commit()

@pytest.mark.asyncio
async def test_tournament_model_constraints(test_db):
    """Test tournament model constraints"""
    async with test_db() as session:
        tournament = Tournament(name="Championship", date="2023-12-25", location="Stadium")
        session.add(tournament)
        await session.commit()

@pytest.mark.asyncio
async def test_match_model_relationships(test_db):
    """Test match model relationships with tournament"""
    async with test_db() as session:
        tournament = Tournament(name="Championship", date="2023-12-25", location="Stadium")
        session.add(tournament)
        await session.commit()
        match = Match(tournament_id=tournament.id, players=["Player1", "Player2"], scheduled_time="2023-12-26T15:00:00")
        session.add(match)
        await session.commit()
        assert match.tournament_id == tournament.id