from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.database import get_db
from app.models.user import User, AuthRefreshToken
from app.core.security import verify_password, create_access_token, create_refresh_token, verify_token
from app.schemas.auth import LoginRequest, RefreshTokenRequest, Token
from app.schemas.common import Error
from datetime import datetime, timedelta
from app.api.deps import get_current_active_user
import hashlib

router = APIRouter()


@router.post("/login", response_model=Token)
def login(login_data: LoginRequest, db: Session = Depends(get_db)):
    """User login with email and password."""
    user = db.query(User).filter(User.email == login_data.email).first()
    
    if not user or not verify_password(login_data.password, user.password_hash):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid credentials",
            headers={"WWW-Authenticate": "Bearer"},
        )
    
    # Create tokens
    access_token = create_access_token(data={"user_id": user.id, "email": user.email})
    refresh_token = create_refresh_token(data={"user_id": user.id})
    
    # Store refresh token hash
    token_hash = hashlib.sha256(refresh_token.encode()).hexdigest()
    expires_at = datetime.utcnow() + timedelta(days=7)
    
    db_refresh_token = AuthRefreshToken(
        user_id=user.id,
        token_hash=token_hash,
        expires_at=expires_at
    )
    db.add(db_refresh_token)
    db.commit()
    
    return Token(token=access_token, refreshToken=refresh_token)


@router.post("/logout")
def logout():
    """Logout user (client should discard tokens)."""
    return {"message": "Logged out"}


@router.post("/refresh", response_model=Token)
def refresh_token(refresh_data: RefreshTokenRequest, db: Session = Depends(get_db)):
    """Refresh access token using refresh token."""
    token_data = verify_token(refresh_data.refreshToken, "refresh")
    if not token_data:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid refresh token"
        )
    
    # Verify refresh token exists in database
    token_hash = hashlib.sha256(refresh_data.refreshToken.encode()).hexdigest()
    db_token = db.query(AuthRefreshToken).filter(
        AuthRefreshToken.token_hash == token_hash,
        AuthRefreshToken.revoked_at.is_(None),
        AuthRefreshToken.expires_at > datetime.utcnow()
    ).first()
    
    if not db_token:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid refresh token"
        )
    
    # Create new access token
    user:User = db.query(User).filter(User.id == token_data.get("user_id")).first()
    access_token = create_access_token(data={"user_id": token_data["user_id"], "email": user.email})
    
    return Token(token=access_token, refreshToken=refresh_data.refreshToken)


@router.post("/2fa/verify")
def verify_2fa(user_id: str, method: str, code: str, db: Session = Depends(get_db)):
    """Verify 2FA code (placeholder implementation)."""
    # This is a placeholder - implement actual 2FA verification
    return {"verified": True}
