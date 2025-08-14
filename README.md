# iMessage API

A FastAPI-based REST API that allows sending iMessages programmatically through macOS Messages app.

## Prerequisites

- macOS operating system
- Python 3.x
- Messages app configured with an active Apple ID

## Setup

1. Clone the repository
2. Create and activate virtual environment:
   ```bash
   python3 -m venv venv
   source venv/bin/activate
   ```
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
4. Run the server:
   ```bash
   python main.py
   ```

The API will be available at `http://0.0.0.0:8001`

## Authentication

The API uses JWT (JSON Web Token) authentication. To use the API endpoints, you need to:

1. Get an access token using your credentials
2. Include the token in subsequent requests

### Get Access Token

**Endpoint:** `POST /token`

**Request Body (form-data):**
```
username: your_username
password: your_password
```

**Response:**
```json
{
    "access_token": "eyJhbGciOiJIUzI1NiIs...",
    "token_type": "bearer"
}
```

### Default Test Credentials
```
Username: testuser
Password: testpass
```

## API Usage

### Send iMessage

**Endpoint:** `POST /send`

**Headers:**
```
Authorization: Bearer <your_access_token>
```

**Request Body:**
```json
{
    "phone": "<phone_number>",
    "message": "Your message here"
}
```

**Response:**
```json
{
    "status": "Message sent successfully",
    "sent_by": "username"
}
```

**Error Responses:**
```json
{
    "detail": "Could not validate credentials"
}
```
```json
{
    "detail": "Incorrect username or password"
}
```
```json
{
    "detail": "Error message"
}
```

## API Documentation

Swagger UI documentation is available at `http://0.0.0.0:8001/docs`

## Notes

- The phone number should be in the format that Messages app recognizes (typically the full number including country code)
- The Messages app must be running and signed in with an active Apple ID
- This API is intended for local use only and should not be exposed to the public internet