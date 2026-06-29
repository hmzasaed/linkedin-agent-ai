"""
Profile analysis routes
"""
import logging
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import get_db
from app.core.security import get_current_user
from app.models.schemas import ProfileResponse
from app.services.profile_service import ProfileService

logger = logging.getLogger(__name__)

router = APIRouter()

profile_service = ProfileService()


@router.get("/me", response_model=ProfileResponse)
async def get_profile(
    current_user: dict = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    """Get current user's LinkedIn profile"""
    try:
        profile = await profile_service.get_user_profile(current_user["user_id"], db)
        if not profile:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Profile not found",
            )
        return profile
    except Exception as e:
        logger.error(f"Error fetching profile: {str(e)}")
        raise HTTPException(status_code=500, detail="Failed to fetch profile")


@router.post("/analyze")
async def analyze_profile(
    current_user: dict = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    """Analyze user's LinkedIn profile and extract insights"""
    try:
        analysis = await profile_service.analyze_profile(current_user["user_id"], db)
        return {
            "status": "analyzed",
            "analysis": analysis,
        }
    except Exception as e:
        logger.error(f"Error analyzing profile: {str(e)}")
        raise HTTPException(status_code=500, detail="Failed to analyze profile")


@router.post("/sync")
async def sync_profile(
    current_user: dict = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    """Sync profile with latest LinkedIn data"""
    try:
        profile = await profile_service.sync_profile_from_linkedin(current_user["user_id"], db)
        return {
            "status": "synced",
            "profile": profile,
        }
    except Exception as e:
        logger.error(f"Error syncing profile: {str(e)}")
        raise HTTPException(status_code=500, detail="Failed to sync profile")


@router.get("/insights")
async def get_profile_insights(
    current_user: dict = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    """Get extracted insights from profile"""
    try:
        insights = await profile_service.get_profile_insights(current_user["user_id"], db)
        return insights
    except Exception as e:
        logger.error(f"Error fetching insights: {str(e)}")
        raise HTTPException(status_code=500, detail="Failed to fetch insights")
