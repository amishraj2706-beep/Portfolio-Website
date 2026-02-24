# Job Portal - User Registration API

A FastAPI-based REST API for user registration in a job portal application with OTP verification support.

## Features

✅ **User Registration**
- Register as Job Seeker or Recruiter
- Email and phone number support
- Secure password hashing with bcrypt

✅ **OTP Verification**
- Email OTP verification
- Phone OTP verification (mock SMS)
- Configurable OTP expiry time
- Maximum attempt limits to prevent brute force

✅ **Duplicate Account Prevention**
- Unique email constraint
- Unique phone constraint
- Database-level integrity

✅ **Verification**
- Separate email and phone verification status
- Track verification methods used

## Project Structure

```
Task 108/
├── app/
│   ├── core/
│   │   └── config.py           # Application settings
│   ├── models/
│   │   ├── user.py             # User database model
│   │   └── otp.py              # OTP verification model
│   ├── routes/
│   │   └── auth.py             # Authentication endpoints
│   ├── schemas/
│   │   └── user.py             # Pydantic validation schemas
│   ├── services/
│   │   ├── auth_service.py     # User registration logic
│   │   ├── otp_service.py      # OTP generation and verification
│   │   └── hash_service.py     # Password hashing utility
│   ├── database.py             # Database configuration
│   └── main.py                 # FastAPI application entry
├── requirements.txt            # Python dependencies
├── .env.example               # Environment variables template
└── README.md                  # This file
```

## Installation

### 1. Clone/Extract the Project
```bash
cd /Users/amish/Desktop/VS-code-Codes/Task\ 108
```

### 2. Create Virtual Environment
```bash
python3 -m venv venv
source venv/bin/activate  # On macOS/Linux
# or
venv\Scripts\activate     # On Windows
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Setup Environment Variables
```bash
cp .env.example .env
# Edit .env if needed (defaults are fine for local development)
```

## Running the Application

### Start the Server
```bash
python -m uvicorn app.main:app --reload
```

The API will be available at: `http://localhost:8000`

**API Documentation:**
- Swagger UI: `http://localhost:8000/docs`
- ReDoc: `http://localhost:8000/redoc`

## API Endpoints

### 1. Register User
**POST** `/api/auth/register`

Register a new user as Job Seeker or Recruiter.

**Request Body:**
```json
{
  "email": "user@example.com",
  "phone": "9876543210",
  "password": "SecurePass123",
  "full_name": "John Doe",
  "role": "job_seeker",
  "verify_via": "email"
}
```

**Response:**
```json
{
  "message": "User registered successfully. Please verify your email.",
  "user": {
    "email": "user@example.com",
    "phone": "9876543210",
    "full_name": "John Doe",
    "role": "job_seeker",
    "is_email_verified": false,
    "is_phone_verified": false,
    "is_active": true,
    "created_at": "2024-02-24T10:30:00"
  },
  "verification_method": "email",
  "verification_sent_to": "user@example.com"
}
```

### 2. Verify OTP
**POST** `/api/auth/verify-otp`

Verify the OTP sent to user's email or phone.

**Request Body:**
```json
{
  "email": "user@example.com",
  "otp_code": "123456"
}
```

or for phone verification:
```json
{
  "phone": "9876543210",
  "otp_code": "123456"
}
```

**Response:**
```json
{
  "message": "Email verified successfully",
  "email": "user@example.com",
  "phone": null,
  "verified": true
}
```

### 3. Resend OTP
**POST** `/api/auth/resend-otp`

Resend OTP to user's email or phone.

**Request Body:**
```json
{
  "email": "user@example.com"
}
```

or for phone:
```json
{
  "phone": "9876543210"
}
```

**Response:**
```json
{
  "message": "OTP sent to your email",
  "sent_to": "user@example.com",
  "method": "email"
}
```

## Configuration

All settings can be configured in `.env` file or `app/core/config.py`:

| Setting | Default | Description |
|---------|---------|-------------|
| `DATABASE_URL` | `sqlite:///./jobportal.db` | Database connection string |
| `OTP_EXPIRY_MINUTES` | 5 | OTP validity period in minutes |
| `OTP_LENGTH` | 6 | Number of digits in OTP |
| `MAX_OTP_ATTEMPTS` | 5 | Maximum OTP verification attempts |
| `DEBUG` | True | Debug mode |

## Key Features Explanation

### 1. Duplicate Account Prevention
- **Email**: Unique constraint at database level
- **Phone**: Optional but unique if provided
- Pre-registration checks in `AuthService`

### 2. OTP Verification
- **Mock Implementation**: Console output for OTP (for development/testing)
- **Email OTP**: `send_otp_email()` in `OTPService`
- **Phone OTP**: `send_otp_sms()` in `OTPService`
- **Automatic Cleanup**: Old unverified OTPs are deleted when new ones are created

### 3. Security Features
- Password hashing using bcrypt
- Email validation using Pydantic EmailStr
- Rate limiting on OTP attempts (max 5 attempts)
- OTP expiry mechanism
- Phone number validation (10 digits for India)

### 4. User Roles
- **Job Seeker**: Users looking for jobs
- **Recruiter**: Users posting jobs

### 5. Verification Tracking
- Separate tracking for email and phone verification
- Users can verify either or both contacts

## Development Notes

### Mock OTP Service
Currently, the OTP is printed to the console. For production, integrate with:
- **Email**: AWS SES, SendGrid, Mailgun
- **SMS**: Twilio, AWS SNS, Nexmo

### Database
- Default: SQLite (development)
- Production: PostgreSQL recommended
- Update `DATABASE_URL` in `.env` to use PostgreSQL

### Testing
Example test requests (using curl):

```bash
# Register user
curl -X POST "http://localhost:8000/api/auth/register" \
  -H "Content-Type: application/json" \
  -d '{
    "email": "john@example.com",
    "password": "SecurePass123",
    "full_name": "John Doe",
    "role": "job_seeker",
    "verify_via": "email"
  }'

# Verify OTP (use the code from console output)
curl -X POST "http://localhost:8000/api/auth/verify-otp" \
  -H "Content-Type: application/json" \
  -d '{
    "email": "john@example.com",
    "otp_code": "123456"
  }'
```

## Error Handling

The API returns appropriate HTTP status codes:

- `200 OK`: Successful request
- `400 Bad Request`: Invalid input or duplicate account
- `404 Not Found`: User or resource not found
- `500 Internal Server Error`: Server error

Example error response:
```json
{
  "detail": "Email already registered"
}
```

## Future Enhancements

- [ ] Password reset functionality
- [ ] Email confirmation before enabling account
- [ ] Two-factor authentication (2FA)
- [ ] Social login integration
- [ ] User profile completion
- [ ] Email templates
- [ ] Rate limiting middleware
- [ ] Logging and monitoring
- [ ] Unit and integration tests

## License

MIT License

## Support

For issues or questions, please refer to the API documentation at `/docs` or contact the development team.
