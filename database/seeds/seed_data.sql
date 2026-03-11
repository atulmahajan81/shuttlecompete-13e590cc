-- SQL Seed Data for ShuttleCompete

INSERT INTO users (id, username, password_hash, role, created_at, updated_at) VALUES
    (gen_random_uuid(), 'admin_user', 'hashedAdmin123', 'admin', NOW() - INTERVAL '15 days', NOW() - INTERVAL '15 days'),
    (gen_random_uuid(), 'john_doe', 'hashedJohnDoe123', 'user', NOW() - INTERVAL '10 days', NOW() - INTERVAL '10 days'),
    (gen_random_uuid(), 'jane_smith', 'hashedJaneSmith123', 'user', NOW() - INTERVAL '5 days', NOW() - INTERVAL '5 days');

INSERT INTO tournaments (id, name, date, location, created_at, updated_at) VALUES
    (gen_random_uuid(), 'Tournament 1', NOW() - INTERVAL '20 days', 'City 1', NOW() - INTERVAL '20 days', NOW() - INTERVAL '20 days'),
    (gen_random_uuid(), 'Tournament 2', NOW() - INTERVAL '15 days', 'City 2', NOW() - INTERVAL '15 days', NOW() - INTERVAL '15 days'),
    (gen_random_uuid(), 'Tournament 3', NOW() - INTERVAL '10 days', 'City 3', NOW() - INTERVAL '10 days', NOW() - INTERVAL '10 days');

-- Note: Actual match and score data need dynamic UUID references, replace 'UUID_MATCH_x' and 'UUID_TOURNAMENT_x' with actual UUIDs

INSERT INTO matches (id, tournament_id, players, scheduled_time, created_at, updated_at) VALUES
    (gen_random_uuid(), (SELECT id FROM tournaments WHERE name='Tournament 1'), ARRAY[(SELECT id FROM users WHERE username='john_doe'), (SELECT id FROM users WHERE username='jane_smith')], NOW() - INTERVAL '3 days', NOW() - INTERVAL '3 days', NOW() - INTERVAL '3 days'),
    (gen_random_uuid(), (SELECT id FROM tournaments WHERE name='Tournament 2'), ARRAY[(SELECT id FROM users WHERE username='john_doe'), (SELECT id FROM users WHERE username='jane_smith')], NOW() - INTERVAL '2 days', NOW() - INTERVAL '2 days', NOW() - INTERVAL '2 days'),
    (gen_random_uuid(), (SELECT id FROM tournaments WHERE name='Tournament 3'), ARRAY[(SELECT id FROM users WHERE username='john_doe'), (SELECT id FROM users WHERE username='jane_smith')], NOW() - INTERVAL '1 days', NOW() - INTERVAL '1 days', NOW() - INTERVAL '1 days');

INSERT INTO scores (id, match_id, score_details, created_at, updated_at) VALUES
    (gen_random_uuid(), (SELECT id FROM matches WHERE scheduled_time = NOW() - INTERVAL '3 days'), '{"player1": 21, "player2": 15}', NOW() - INTERVAL '3 days', NOW() - INTERVAL '3 days'),
    (gen_random_uuid(), (SELECT id FROM matches WHERE scheduled_time = NOW() - INTERVAL '2 days'), '{"player1": 19, "player2": 21}', NOW() - INTERVAL '2 days', NOW() - INTERVAL '2 days'),
    (gen_random_uuid(), (SELECT id FROM matches WHERE scheduled_time = NOW() - INTERVAL '1 days'), '{"player1": 18, "player2": 21}', NOW() - INTERVAL '1 days', NOW() - INTERVAL '1 days');