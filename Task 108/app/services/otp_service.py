import random
import string
from datetime import datetime, timedelta
from sqlalchemy.orm import Session
from app.models.otp import OTPVerification, OTPMethod
from app.core.config import settings


class OTPService:
    """Service for OTP management and verification"""
    
    @staticmethod
    def generate_otp(length: int = None) -> str:
        """Generate a random OTP"""
        if length is None:
            length = settings.OTP_LENGTH
        return ''.join(random.choices(string.digits, k=length))
    
    @staticmethod
    def create_otp(
        db: Session,
        email: str = None,
        phone: str = None,
        method: OTPMethod = OTPMethod.EMAIL
    ) -> OTPVerification:
        """Create and store a new OTP"""
        otp_code = OTPService.generate_otp()
        expires_at = datetime.utcnow() + timedelta(minutes=settings.OTP_EXPIRY_MINUTES)
        
        # Delete any existing unverified OTPs for this contact
        if email:
            db.query(OTPVerification).filter(
                OTPVerification.email == email,
                OTPVerification.is_verified == 0
            ).delete()
        
        if phone:
            db.query(OTPVerification).filter(
                OTPVerification.phone == phone,
                OTPVerification.is_verified == 0
            ).delete()
        
        otp_record = OTPVerification(
            email=email,
            phone=phone,
            otp_code=otp_code,
            method=method,
            expires_at=expires_at,
            is_verified=0,
            attempt_count=0
        )
        
        db.add(otp_record)
        db.commit()
        db.refresh(otp_record)
        
        return otp_record
    
    @staticmethod
    def verify_otp(
        db: Session,
        otp_code: str,
        email: str = None,
        phone: str = None
    ) -> tuple[bool, str]:
        """
        Verify an OTP code
        Returns: (is_valid, message)
        """
        # Query for OTP record
        query = db.query(OTPVerification).filter(
            OTPVerification.is_verified == 0
        )
        
        if email:
            query = query.filter(OTPVerification.email == email)
        elif phone:
            query = query.filter(OTPVerification.phone == phone)
        else:
            return False, "No email or phone provided"
        
        otp_record = query.order_by(OTPVerification.created_at.desc()).first()
        
        if not otp_record:
            return False, "No pending OTP found. Please request a new OTP."
        
        # Check if OTP has expired
        if datetime.utcnow() > otp_record.expires_at:
            return False, "OTP has expired. Please request a new one."
        
        # Check attempt count
        if otp_record.attempt_count >= settings.MAX_OTP_ATTEMPTS:
            return False, "Maximum OTP attempts exceeded. Please request a new OTP."
        
        # Increment attempt count
        otp_record.attempt_count += 1
        
        # Verify OTP code
        if otp_record.otp_code != otp_code:
            db.commit()
            remaining_attempts = settings.MAX_OTP_ATTEMPTS - otp_record.attempt_count
            return False, f"Invalid OTP. {remaining_attempts} attempts remaining."
        
        # Mark as verified
        otp_record.is_verified = 1
        db.commit()
        
        return True, "OTP verified successfully"
    
    @staticmethod
    def send_otp_email(email: str, otp_code: str) -> bool:
        """
        Mock email OTP sending
        In production, integrate with email service like SendGrid, AWS SES, etc.
        """
        print(f"\n{'='*60}")
        print(f"📧 MOCK EMAIL OTP SENT")
        print(f"{'='*60}")
        print(f"TO: {email}")
        print(f"Subject: Your OTP Verification Code")
        print(f"\nYour OTP verification code is: {otp_code}")
        print(f"This code will expire in {settings.OTP_EXPIRY_MINUTES} minutes.")
        print(f"Please do not share this code with anyone.")
        print(f"{'='*60}\n")
        return True
    
    @staticmethod
    def send_otp_sms(phone: str, otp_code: str) -> bool:
        """
        Mock SMS OTP sending
        In production, integrate with SMS service like Twilio, AWS SNS, etc.
        """
        print(f"\n{'='*60}")
        print(f"📱 MOCK SMS OTP SENT")
        print(f"{'='*60}")
        print(f"TO: +91{phone}")
        print(f"Your OTP verification code is: {otp_code}")
        print(f"This code will expire in {settings.OTP_EXPIRY_MINUTES} minutes.")
        print(f"{'='*60}\n")
        return True


otp_service = OTPService()
