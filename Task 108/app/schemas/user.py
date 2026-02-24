from pydantic import BaseModel, EmailStr, Field
from typing import Optional
from app.models.user import UserRole


class UserRegisterRequest(BaseModel):
    """Schema for user registration request"""
    email: EmailStr
    phone: Optional[str] = Field(None, pattern=r"^\d{10}$")
    password: str = Field(..., min_length=8, description="Password must be at least 8 characters")
    full_name: str = Field(..., min_length=1, max_length=255)
    role: UserRole = UserRole.JOB_SEEKER
    verify_via: str = Field("email", pattern="^(email|phone)$")  # email or phone for OTP
    
    class Config:
        json_schema_extra = {
            "example": {
                "email": "user@example.com",
                "phone": "9876543210",
                "password": "SecurePass123",
                "full_name": "John Doe",
                "role": "job_seeker",
                "verify_via": "email"
            }
        }


class OTPVerifyRequest(BaseModel):
    """Schema for OTP verification"""
    email: Optional[EmailStr] = None
    phone: Optional[str] = Field(None, pattern=r"^\d{10}$")
    otp_code: str = Field(..., min_length=6, max_length=6)
    
    class Config:
        json_schema_extra = {
            "example": {
                "email": "user@example.com",
                "otp_code": "123456"
            }
        }


class ResendOTPRequest(BaseModel):
    """Schema for resending OTP"""
    email: Optional[EmailStr] = None
    phone: Optional[str] = Field(None, pattern=r"^\d{10}$")
    
    class Config:
        json_schema_extra = {
            "example": {
                "email": "user@example.com"
            }
        }


class UserResponse(BaseModel):
    """Schema for user response"""
    email: str
    phone: Optional[str]
    full_name: str
    role: UserRole
    is_email_verified: bool
    is_phone_verified: bool
    is_active: bool
    created_at: Optional[str]
    
    class Config:
        from_attributes = True


class RegistrationResponse(BaseModel):
    """Schema for registration response"""
    message: str
    user: UserResponse
    verification_method: str
    verification_sent_to: str
    
    class Config:
        json_schema_extra = {
            "example": {
                "message": "User registered successfully. Please verify your email.",
                "user": {
                    "email": "user@example.com",
                    "phone": "9876543210",
                    "full_name": "John Doe",
                    "role": "job_seeker",
                    "is_email_verified": False,
                    "is_phone_verified": False,
                    "is_active": True,
                    "created_at": "2024-02-24T10:30:00"
                },
                "verification_method": "email",
                "verification_sent_to": "user@example.com"
            }
        }


class OTPVerificationResponse(BaseModel):
    """Schema for OTP verification response"""
    message: str
    email: Optional[str]
    phone: Optional[str]
    verified: bool
    
    class Config:
        json_schema_extra = {
            "example": {
                "message": "Email verified successfully",
                "email": "user@example.com",
                "phone": None,
                "verified": True
            }
        }
