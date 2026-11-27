# UserForm Backend

A FastAPI backend for user registration, user lookup, and email delivery. User records are stored in MongoDB; email is sent through Gmail SMTP.

## Features

- User registration with Pydantic validation
- User lookup by email
- Email delivery through Gmail SMTP
- Modular routers, services, and models
- API-key protection for user lookup and email delivery
- Unique MongoDB index on user email

## Requirements

- Python 3.10 or later
- MongoDB connection string
- Gmail account and App Password, if using the email endpoint

## Setup

Run these commands in PowerShell from the project directory:

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
```

Create a `.env` file in the project root with your own values:

```dotenv
MONGO_URL=mongodb+srv://<username>:<password>@<cluster>/<database>
DB_NAME=userform_db
EMAIL=your-address@gmail.com
PASSCODE=your-gmail-app-password
API_KEY=replace-with-a-long-random-secret
CORS_ORIGINS=http://localhost:3000
```

`MONGO_URL` and `API_KEY` are required for normal operation. `EMAIL` and `PASSCODE` are required to send email. For Gmail, use an App Password rather than your account password. Keep `.env` private and never commit it.

To allow more than one frontend origin, provide a comma-separated `CORS_ORIGINS` value. Configure only trusted origins in production.

## Run

```powershell
uvicorn app.main:app --reload
```

The API is available at `http://127.0.0.1:8000`. Interactive API documentation is at `http://127.0.0.1:8000/docs`.

On startup, the application creates a unique index on the MongoDB `email` field. If the collection already contains duplicate email addresses, remove those duplicates before starting the application.

## Endpoints

### Register a user

`POST /adduser` — no API key required.

```json
{
  "firstname": "Jane",
  "lastname": "Doe",
  "email": "jane@example.com",
  "phonenumber": "+15551234567",
  "gender": "unspecified",
  "subjects": ["Math", "Science"],
  "about": "Student"
}
```

### Fetch a user

`GET /getuser?email=jane@example.com` — requires the `X-API-Key` header.

### Send an email

`POST /send-email` — requires the `X-API-Key` header.

```json
{
  "recipient": "recipient@example.com",
  "subject": "Hello",
  "body": "Message text"
}
```

The API key is a shared secret for trusted server-to-server callers. Do not put it in browser or mobile-app code; clients cannot keep embedded secrets private.
