from datetime import datetime, timedelta
import random
import uuid

# Generate seed data for ShuttleCompete

users = [
    {
        'id': uuid.uuid4(),
        'username': 'admin_user',
        'password_hash': 'hashedAdmin123',
        'role': 'admin',
        'created_at': datetime.now() - timedelta(days=random.randint(1, 30)),
        'updated_at': datetime.now() - timedelta(days=random.randint(1, 30))
    },
    {
        'id': uuid.uuid4(),
        'username': 'john_doe',
        'password_hash': 'hashedJohnDoe123',
        'role': 'user',
        'created_at': datetime.now() - timedelta(days=random.randint(1, 30)),
        'updated_at': datetime.now() - timedelta(days=random.randint(1, 30))
    },
    {
        'id': uuid.uuid4(),
        'username': 'jane_smith',
        'password_hash': 'hashedJaneSmith123',
        'role': 'user',
        'created_at': datetime.now() - timedelta(days=random.randint(1, 30)),
        'updated_at': datetime.now() - timedelta(days=random.randint(1, 30))
    },
]

tournaments = [
    {
        'id': uuid.uuid4(),
        'name': f'Tournament {i}',
        'date': datetime.now().date() - timedelta(days=random.randint(1, 30)),
        'location': f'City {i}',
        'created_at': datetime.now() - timedelta(days=random.randint(1, 30)),
        'updated_at': datetime.now() - timedelta(days=random.randint(1, 30))
    } for i in range(1, 4)
]

matches = []
scores = []

for i, tournament in enumerate(tournaments, start=1):
    for j in range(1, 4):  # 3 matches per tournament
        match_id = uuid.uuid4()
        matches.append({
            'id': match_id,
            'tournament_id': tournament['id'],
            'players': [users[1]['id'], users[2]['id']],
            'scheduled_time': datetime.now() - timedelta(days=random.randint(1, 30)),
            'created_at': datetime.now() - timedelta(days=random.randint(1, 30)),
            'updated_at': datetime.now() - timedelta(days=random.randint(1, 30))
        })
        scores.append({
            'id': uuid.uuid4(),
            'match_id': match_id,
            'score_details': {'player1': random.randint(0, 21), 'player2': random.randint(0, 21)},
            'created_at': datetime.now() - timedelta(days=random.randint(1, 30)),
            'updated_at': datetime.now() - timedelta(days=random.randint(1, 30))
        })

print('Users:', users)
print('Tournaments:', tournaments)
print('Matches:', matches)
print('Scores:', scores)