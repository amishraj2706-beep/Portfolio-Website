"""
Test script to demonstrate API usage
Run this script using: python -m pytest test_api.py -v
Or use curl commands to test the API manually
"""

import pytest
from fastapi.testclient import TestClient
from app.main import app
from app.database import SessionLocal, init_db

client = TestClient(app)


@pytest.fixture(scope="session", autouse=True)
def setup_database():
    """Setup database before running tests"""
    init_db()
    yield


class TestUserRegistration:
    """Test user registration endpoints"""
    
    def test_register_job_seeker_with_email_verification(self):
        """Test registering a job seeker with email verification"""
        response = client.post(
            "/api/auth/register",
            json={
                "email": "jobseeker1@example.com",
                "phone": "9001234567",
                "password": "SecurePassword123",
                "full_name": "John Doe",
                "role": "job_seeker",
                "verify_via": "email"
            }
        )
        assert response.status_code == 200
        data = response.json()
        assert data["user"]["email"] == "jobseeker1@example.com"
        assert data["user"]["role"] == "job_seeker"
        assert data["user"]["is_email_verified"] == False
        assert data["verification_method"] == "email"
    
    def test_register_recruiter_with_phone_verification(self):
        """Test registering a recruiter with phone verification"""
        response = client.post(
            "/api/auth/register",
            json={
                "email": "recruiter1@example.com",
                "phone": "9876543210",
                "password": "SecurePassword456",
                "full_name": "Jane Smith",
                "role": "recruiter",
                "verify_via": "phone"
            }
        )
        assert response.status_code == 200
        data = response.json()
        assert data["user"]["email"] == "recruiter1@example.com"
        assert data["user"]["role"] == "recruiter"
        assert data["verification_method"] == "phone"
        assert data["verification_sent_to"] == "9876543210"
    
    def test_register_with_duplicate_email(self):
        """Test that duplicate email registration fails"""
        # First registration
        client.post(
            "/api/auth/register",
            json={
                "email": "duplicate@example.com",
                "password": "SecurePassword789",
                "full_name": "First User",
                "role": "job_seeker",
                "verify_via": "email"
            }
        )
        
        # Attempt duplicate registration
        response = client.post(
            "/api/auth/register",
            json={
                "email": "duplicate@example.com",
                "password": "DifferentPassword123",
                "full_name": "Different User",
                "role": "recruiter",
                "verify_via": "email"
            }
        )
        assert response.status_code == 400
        assert "already registered" in response.json()["detail"]
    
    def test_register_with_duplicate_phone(self):
        """Test that duplicate phone registration fails"""
        # First registration
        client.post(
            "/api/auth/register",
            json={
                "email": "user1@example.com",
                "phone": "9111111111",
                "password": "SecurePassword123",
                "full_name": "User One",
                "role": "job_seeker",
                "verify_via": "email"
            }
        )
        
        # Attempt duplicate phone registration
        response = client.post(
            "/api/auth/register",
            json={
                "email": "user2@example.com",
                "phone": "9111111111",
                "password": "SecurePassword456",
                "full_name": "User Two",
                "role": "recruiter",
                "verify_via": "phone"
            }
        )
        assert response.status_code == 400
        assert "Phone number already registered" in response.json()["detail"]
    
    def test_register_with_invalid_email(self):
        """Test registration with invalid email"""
        response = client.post(
            "/api/auth/register",
            json={
                "email": "not-an-email",
                "password": "SecurePassword123",
                "full_name": "Invalid Email User",
                "role": "job_seeker",
                "verify_via": "email"
            }
        )
        assert response.status_code == 422  # Validation error
    
    def test_register_with_short_password(self):
        """Test registration with password less than 8 characters"""
        response = client.post(
            "/api/auth/register",
            json={
                "email": "user@example.com",
                "password": "short",
                "full_name": "User",
                "role": "job_seeker",
                "verify_via": "email"
            }
        )
        assert response.status_code == 422  # Validation error
    
    def test_register_with_invalid_phone_length(self):
        """Test registration with invalid phone length"""
        response = client.post(
            "/api/auth/register",
            json={
                "email": "user@example.com",
                "phone": "123",  # Too short
                "password": "SecurePassword123",
                "full_name": "User",
                "role": "job_seeker",
                "verify_via": "email"
            }
        )
        assert response.status_code == 422  # Validation error


class TestOTPVerification:
    """Test OTP verification endpoints"""
    
    def test_verify_otp_with_valid_code(self):
        """Test OTP verification with valid code"""
        # First register a user
        reg_response = client.post(
            "/api/auth/register",
            json={
                "email": "otp_test@example.com",
                "password": "SecurePassword123",
                "full_name": "OTP Test User",
                "role": "job_seeker",
                "verify_via": "email"
            }
        )
        assert reg_response.status_code == 200
        
        # Get OTP from console (in mock, it's printed)
        # For testing, we need to extract it from the database
        from app.database import SessionLocal
        from app.models.otp import OTPVerification
        
        db = SessionLocal()
        otp_record = db.query(OTPVerification).filter(
            OTPVerification.email == "otp_test@example.com",
            OTPVerification.is_verified == 0
        ).first()
        db.close()
        
        assert otp_record is not None
        otp_code = otp_record.otp_code
        
        # Verify OTP
        verify_response = client.post(
            "/api/auth/verify-otp",
            json={
                "email": "otp_test@example.com",
                "otp_code": otp_code
            }
        )
        assert verify_response.status_code == 200
        assert verify_response.json()["verified"] == True
    
    def test_verify_otp_with_invalid_code(self):
        """Test OTP verification with invalid code"""
        # Register a user
        client.post(
            "/api/auth/register",
            json={
                "email": "invalid_otp@example.com",
                "password": "SecurePassword123",
                "full_name": "Invalid OTP User",
                "role": "job_seeker",
                "verify_via": "email"
            }
        )
        
        # Try to verify with wrong OTP
        response = client.post(
            "/api/auth/verify-otp",
            json={
                "email": "invalid_otp@example.com",
                "otp_code": "000000"
            }
        )
        assert response.status_code == 400
        assert "Invalid OTP" in response.json()["detail"]
    
    def test_verify_otp_max_attempts_exceeded(self):
        """Test that OTP verification fails after max attempts"""
        # Register user
        client.post(
            "/api/auth/register",
            json={
                "email": "max_attempts@example.com",
                "password": "SecurePassword123",
                "full_name": "Max Attempts User",
                "role": "job_seeker",
                "verify_via": "email"
            }
        )
        
        # Try invalid OTP 5 times
        for i in range(5):
            response = client.post(
                "/api/auth/verify-otp",
                json={
                    "email": "max_attempts@example.com",
                    "otp_code": f"00000{i}"
                }
            )
            if i < 4:
                assert response.status_code == 400
            else:
                assert response.status_code == 400
                assert "Maximum OTP attempts exceeded" in response.json()["detail"]


class TestHealthCheck:
    """Test health check endpoints"""
    
    def test_root_endpoint(self):
        """Test root endpoint"""
        response = client.get("/")
        assert response.status_code == 200
        assert "Welcome to Job Portal API" in response.json()["message"]
    
    def test_health_check(self):
        """Test health check endpoint"""
        response = client.get("/health")
        assert response.status_code == 200
        assert response.json()["status"] == "healthy"


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
