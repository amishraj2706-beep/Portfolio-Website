from sqlalchemy import Column, String, DateTime, Integer, Enum
from sqlalchemy.sql import func
from app.database import Base
import enum


class OTPMethod(str, enum.Enum):
    """OTP delivery methods"""
    EMAIL = "email"
    PHONE = "phone"


class OTPVerification(Base):
    """OTP verification model"""
    
    __tablename__ = "otp_verifications"
    
    id = Column(Integer, primary_key=True, index=True)
    email = Column(String(255), nullable=True, index=True)
    phone = Column(String(20), nullable=True, index=True)
    otp_code = Column(String(10), nullable=False)
    method = Column(Enum(OTPMethod), nullable=False)
    is_verified = Column(Integer, default=0)  # 0: not verified, 1: verified
    attempt_count = Column(Integer, default=0)
    created_at = Column(DateTime, server_default=func.now())
    expires_at = Column(DateTime, nullable=False)
    
    def __repr__(self):
        return f"<OTPVerification(email={self.email}, phone={self.phone}, method={self.method})>"
