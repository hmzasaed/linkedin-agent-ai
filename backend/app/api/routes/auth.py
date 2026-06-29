"""
Authentication routes
"""
import logging
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import get_db
from app.core.security import create_access_token, get_current_user
from app.models.schemas import LoginRequest, TokenResponse, UserResponse
from app.services.auth_service import AuthService

logger = logging.getLogger(__name__)

router = APIRouter()

auth_service = AuthService()


@router.post("/login", response_model=TokenResponse)
async def login(request: LoginRequest, db: AsyncSession = Depends(get_db)):
    """Login with email and password"""
    try:
        token = await auth_service.authenticate_user(request.email, request.password, db)
        if not token:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Invalid credentials",
            )
        return token
    except Exception as e:
        logger.error(f"Login error: {str(e)}")
        raise HTTPException(status_code=500, detail="Login failed")


@router.get("/linkedin-auth-url")
async def get_linkedin_auth_url():
    """Get LinkedIn OAuth URL"""
    try:
        url = await auth_service.get_linkedin_auth_url()
        return {"auth_url": url}
    except Exception as e:
        logger.error(f"Error getting LinkedIn auth URL: {str(e)}")
        raise HTTPException(status_code=500, detail="Failed to get auth URL")


@router.get("/callback")
async def linkedin_callback(code: str, state: str, db: AsyncSession = Depends(get_db)):
    """Handle LinkedIn OAuth callback"""
    try:
        token = await auth_service.handle_linkedin_callback(code, state, db)
        return token
    except Exception as e:
        logger.error(f"Callback error: {str(e)}")
        raise HTTPException(status_code=500, detail="Authentication failed")


@router.get("/me", response_model=UserResponse)
async def get_current_user_info(current_user: dict = Depends(get_current_user)):
    """Get current user information"""
    return current_user


@router.post("/logout")
async def logout(current_user: dict = Depends(get_current_user)):
    """Logout user"""
    return {"message": "Logged out successfully"}


@router.post("/refresh-token", response_model=TokenResponse)
async def refresh_token(current_user: dict = Depends(get_current_user)):
    """Refresh JWT token"""
    try:
        token = await auth_service.refresh_user_token(current_user["user_id"])
        return token
    except Exception as e:
        logger.error(f"Token refresh error: {str(e)}")
        raise HTTPException(status_code=500, detail="Failed to refresh token")
