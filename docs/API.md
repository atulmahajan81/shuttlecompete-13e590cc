# API Reference

This document provides a comprehensive overview of the available API endpoints for ShuttleCompete.

## Authentication Endpoints

### POST /api/v1/auth/register

**Description**: Register a new user.

**Request Body**:
```json
{
  "username": "string",
  "password": "string",
  "role": "string"
}
```

**Response**:
```json
{
  "id": "UUID",
  "username": "string",
  "role": "string"
}
```

---

### POST /api/v1/auth/login

**Description**: Authenticate user and return JWT token.

**Request Body**:
```json
{
  "username": "string",
  "password": "string"
}
```

**Response**:
```json
{
  "access_token": "string",
  "refresh_token": "string"
}
```

---

### POST /api/v1/auth/refresh

**Description**: Refresh access token using refresh token.

**Request Body**:
```json
{
  "refresh_token": "string"
}
```

**Response**:
```json
{
  "access_token": "string"
}
```

---

### POST /api/v1/auth/logout

**Description**: Logout user and invalidate token.

**Response**:
```json
{
  "message": "Logged out successfully"
}
```

## Tournament Endpoints

### POST /api/v1/tournaments

**Description**: Create a new tournament.

**Request Body**:
```json
{
  "name": "string",
  "date": "date",
  "location": "string"
}
```

**Response**:
```json
{
  "id": "UUID",
  "name": "string",
  "date": "date"
}
```

---

### GET /api/v1/tournaments

**Description**: List all tournaments.

**Response**:
```json
{
  "tournaments": [
    {
      "id": "UUID",
      "name": "string",
      "date": "date"
    }
  ]
}
```

#### Query Parameters
- `page`: Pagination page number
- `limit`: Number of items per page

---

### PUT /api/v1/tournaments/{id}

**Description**: Update tournament details.

**Request Body**:
```json
{
  "name": "string",
  "date": "date",
  "location": "string"
}
```

**Response**:
```json
{
  "id": "UUID",
  "name": "string",
  "date": "date"
}
```

---

### DELETE /api/v1/tournaments/{id}

**Description**: Delete a tournament.

**Response**:
```json
{
  "message": "Tournament deleted successfully"
}
```

## Match Endpoints

### POST /api/v1/matches

**Description**: Schedule a new match.

**Request Body**:
```json
{
  "tournament_id": "UUID",
  "players": ["UUID"]
}
```

**Response**:
```json
{
  "id": "UUID",
  "tournament_id": "UUID",
  "players": ["UUID"]
}
```

---

### GET /api/v1/matches

**Description**: List all matches for a tournament.

**Response**:
```json
{
  "matches": [
    {
      "id": "UUID",
      "tournament_id": "UUID",
      "players": ["UUID"]
    }
  ]
}
```

#### Query Parameters
- `tournament_id`: Filter matches by tournament
- `page`: Pagination page number
- `limit`: Number of items per page