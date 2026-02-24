from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.database import get_db
from app.schemas.user import (
    UserRegisterRequest,
    OTPVerifyRequest,
    ResendOTPRequest,
    RegistrationResponse,
    OTPVerificationResponse
)
from app.models.user import UserRole
from app.models.otp import OTPMethod
from app.services.auth_service import auth_service
from app.services.otp_service import otp_service

router = APIRouter(prefix="/api/auth", tags=["Authentication"])


@router.post("/register", response_model=RegistrationResponse)
async def register(
    request: UserRegisterRequest,
    db: Session = Depends(get_db)
):
    """
    Register a new user (Job Seeker or Recruiter)
    
    - **email**: User email address (required)
    - **phone**: User phone number (optional, 10 digits)
    - **password**: Password (minimum 8 characters)
    - **full_name**: User's full name
    - **role**: User role - "job_seeker" or "recruiter"
    - **verify_via**: Verification method - "email" or "phone"
    """
    
    # Validate that verify_via method has corresponding contact
    if request.verify_via == "email" and not request.email:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Email is required when verify_via is 'email'"
        )
    
    if request.verify_via == "phone" and not request.phone:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Phone is required when verify_via is 'phone'"
        )
    
    # Register user
    user, success, message = auth_service.register_user(
        db=db,
        email=request.email,
        phone=request.phone,
        password=request.password,
        full_name=request.full_name,
        role=request.role,
        verify_via=request.verify_via
    )
    
    if not success:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=message
        )
    
    # Create and send OTP
    if request.verify_via == "email":
        otp_record = otp_service.create_otp(
            db=db,
            email=request.email,
            method=OTPMethod.EMAIL
        )
        # Send mock email OTP
        otp_service.send_otp_email(request.email, otp_record.otp_code)
        verification_sent_to = request.email
    else:  # phone
        otp_record = otp_service.create_otp(
            db=db,
            phone=request.phone,
            method=OTPMethod.PHONE
        )
        # Send mock SMS OTP
        otp_service.send_otp_sms(request.phone, otp_record.otp_code)
        verification_sent_to = request.phone
    
    return RegistrationResponse(
        message=f"User registered successfully. Please verify your {request.verify_via}.",
        user=user,
        verification_method=request.verify_via,
        verification_sent_to=verification_sent_to
    )


@router.post("/verify-otp", response_model=OTPVerificationResponse)
async def verify_otp(
    request: OTPVerifyRequest,
    db: Session = Depends(get_db)
):
    """
    Verify user's email or phone using OTP
    
    - **email**: User email (for email verification)
    - **phone**: User phone (for phone verification)
    - **otp_code**: 6-digit OTP code
    """
    
    if not request.email and not request.phone:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Either email or phone must be provided"
        )
    
    # Verify OTP
    is_valid, message = otp_service.verify_otp(
        db=db,
        otp_code=request.otp_code,
        email=request.email,
        phone=request.phone
    )
    
    if not is_valid:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=message
        )
    
    # Get user and mark contact as verified
    if request.email:
        user = auth_service.get_user_by_email(db, request.email)
        method = "email"
    else:
        user = auth_service.get_user_by_phone(db, request.phone)
        method = "phone"
    
    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found"
        )
    
    # Mark contact as verified
    auth_service.verify_user_contact(db, user, method)
    
    return OTPVerificationResponse(
        message=f"{method.capitalize()} verified successfully",
        email=request.email,
        phone=request.phone,
        verified=True
    )


@router.post("/resend-otp")
async def resend_otp(
    request: ResendOTPRequest,
    db: Session = Depends(get_db)
):
    """
    Resend OTP to user's email or phone
    
    - **email**: User email
    - **phone**: User phone number
    """
    
    if not request.email and not request.phone:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Either email or phone must be provided"
        )
    
    # Create new OTP
    if request.email:
        # Check if user exists
        user = auth_service.get_user_by_email(db, request.email)
        if not user:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="User not found"
            )
        
        otp_record = otp_service.create_otp(
            db=db,
            email=request.email,
            method=OTPMethod.EMAIL
        )
        otp_service.send_otp_email(request.email, otp_record.otp_code)
        
        return {
            "message": "OTP sent to your email",
            "sent_to": request.email,
            "method": "email"
        }
    
    else:  # phone
        # Check if user exists
        user = auth_service.get_user_by_phone(db, request.phone)
        if not user:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="User not found"
            )
        
        otp_record = otp_service.create_otp(
            db=db,
            phone=request.phone,
            method=OTPMethod.PHONE
        )
        otp_service.send_otp_sms(request.phone, otp_record.otp_code)
        
        return {
            "message": "OTP sent to your phone",
            "sent_to": request.phone,
            "method": "phone"
        }
