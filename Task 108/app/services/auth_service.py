from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError
from app.models.user import User, UserRole
from app.models.otp import OTPMethod
from app.services.hash_service import hash_service
from app.services.otp_service import otp_service


class AuthService:
    """Service for user authentication and registration"""
    
    @staticmethod
    def check_email_exists(db: Session, email: str) -> bool:
        """Check if email is already registered"""
        return db.query(User).filter(User.email == email).first() is not None
    
    @staticmethod
    def check_phone_exists(db: Session, phone: str) -> bool:
        """Check if phone is already registered"""
        if not phone:
            return False
        return db.query(User).filter(User.phone == phone).first() is not None
    
    @staticmethod
    def register_user(
        db: Session,
        email: str,
        phone: str,
        password: str,
        full_name: str,
        role: UserRole,
        verify_via: str
    ) -> tuple[User, bool, str]:
        """
        Register a new user
        Returns: (user, success, message)
        """
        
        # Check for existing email
        if AuthService.check_email_exists(db, email):
            return None, False, "Email already registered"
        
        # Check for existing phone
        if phone and AuthService.check_phone_exists(db, phone):
            return None, False, "Phone number already registered"
        
        try:
            # Hash password
            password_hash = hash_service.hash_password(password)
            
            # Create new user
            new_user = User(
                email=email,
                phone=phone,
                password_hash=password_hash,
                full_name=full_name,
                role=role,
                is_email_verified=False,
                is_phone_verified=False,
                is_active=True
            )
            
            db.add(new_user)
            db.commit()
            db.refresh(new_user)
            
            return new_user, True, "User registered successfully"
        
        except IntegrityError as e:
            db.rollback()
            return None, False, f"Registration failed: {str(e)}"
        except Exception as e:
            db.rollback()
            return None, False, f"An error occurred: {str(e)}"
    
    @staticmethod
    def verify_user_contact(
        db: Session,
        user: User,
        method: str
    ) -> bool:
        """Mark user's email or phone as verified"""
        try:
            if method == "email":
                user.is_email_verified = True
            elif method == "phone":
                user.is_phone_verified = True
            
            db.commit()
            return True
        except Exception as e:
            db.rollback()
            print(f"Error verifying user: {str(e)}")
            return False
    
    @staticmethod
    def get_user_by_email(db: Session, email: str) -> User:
        """Get user by email"""
        return db.query(User).filter(User.email == email).first()
    
    @staticmethod
    def get_user_by_phone(db: Session, phone: str) -> User:
        """Get user by phone"""
        return db.query(User).filter(User.phone == phone).first()


auth_service = AuthService()
