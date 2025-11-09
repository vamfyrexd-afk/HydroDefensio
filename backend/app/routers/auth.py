from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from datetime import timedelta
from app.core.config import settings
from app.core.security import verify_password, get_password_hash, create_access_token
from app.core.deps import get_current_user
from app.db.session import get_db
from app.models.user import User, UserRole
from app.schemas import (
    UserCreate, UserResponse, UserLogin, TokenData,
    PasswordResetRequest, PasswordReset
)

router = APIRouter(prefix="/auth", tags=["auth"])


@router.post("/signup", response_model=TokenData, status_code=status.HTTP_201_CREATED)
def signup(user_data: UserCreate, db: Session = Depends(get_db)):
    """Create a new user account."""
    # Check if user exists
    existing_user = db.query(User).filter(User.email == user_data.email).first()
    if existing_user:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Email already registered"
        )
    
    # Create user
    hashed_password = get_password_hash(user_data.password)
    user = User(
        email=user_data.email,
        hashed_password=hashed_password,
        role=UserRole.PUBLIC
    )
    db.add(user)
    db.commit()
    db.refresh(user)
    
    # Generate token
    access_token = create_access_token(
        data={"sub": user.id, "role": user.role.value}
    )
    
    return TokenData(
        token=access_token,
        user=UserResponse.model_validate(user)
    )


@router.post("/login", response_model=TokenData)
def login(credentials: UserLogin, db: Session = Depends(get_db)):
    """Authenticate user and return JWT token."""
    user = db.query(User).filter(User.email == credentials.email).first()
    if not user or not verify_password(credentials.password, user.hashed_password):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect email or password",
            headers={"WWW-Authenticate": "Bearer"},
        )
    
    # Generate token
    access_token = create_access_token(
        data={"sub": user.id, "role": user.role.value}
    )
    
    return TokenData(
        token=access_token,
        user=UserResponse.model_validate(user)
    )


@router.post("/request-reset")
def request_password_reset(reset_request: PasswordResetRequest, db: Session = Depends(get_db)):
    """Request password reset (stub - returns success)."""
    # In production, send email with reset token
    return {"message": "Password reset email sent (stub)"}


@router.post("/reset")
def reset_password(reset_data: PasswordReset, db: Session = Depends(get_db)):
    """Reset password (stub - returns success)."""
    # In production, validate token and update password
    return {"message": "Password reset successful (stub)"}


@router.get("/me", response_model=UserResponse)
def get_current_user_info(current_user: User = Depends(get_current_user)):
    """Get current authenticated user info."""
    return UserResponse.model_validate(current_user)

