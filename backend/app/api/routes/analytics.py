"""
Analytics routes
"""
import logging
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import get_db
from app.core.security import get_current_user
from app.models.schemas import AnalyticsResponse
from app.services.analytics_service import AnalyticsService

logger = logging.getLogger(__name__)

router = APIRouter()

analytics_service = AnalyticsService()


@router.get("/summary")
async def get_analytics_summary(
    current_user: dict = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    """Get analytics summary"""
    try:
        summary = await analytics_service.get_summary(current_user["user_id"], db)
        return summary
    except Exception as e:
        logger.error(f"Error fetching analytics summary: {str(e)}")
        raise HTTPException(status_code=500, detail="Failed to fetch analytics")


@router.get("/history", response_model=list[AnalyticsResponse])
async def get_analytics_history(
    days: int = 30,
    current_user: dict = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    """Get analytics history for last N days"""
    try:
        history = await analytics_service.get_history(current_user["user_id"], days, db)
        return history
    except Exception as e:
        logger.error(f"Error fetching analytics history: {str(e)}")
        raise HTTPException(status_code=500, detail="Failed to fetch analytics history")


@router.get("/engagement")
async def get_engagement_metrics(
    current_user: dict = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    """Get engagement metrics"""
    try:
        metrics = await analytics_service.get_engagement_metrics(current_user["user_id"], db)
        return metrics
    except Exception as e:
        logger.error(f"Error fetching engagement metrics: {str(e)}")
        raise HTTPException(status_code=500, detail="Failed to fetch engagement metrics")


@router.get("/best-times")
async def get_best_posting_times(
    current_user: dict = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    """Get best times to post"""
    try:
        times = await analytics_service.get_best_posting_times(current_user["user_id"], db)
        return times
    except Exception as e:
        logger.error(f"Error fetching best posting times: {str(e)}")
        raise HTTPException(status_code=500, detail="Failed to fetch posting times")


@router.post("/sync")
async def sync_analytics(
    current_user: dict = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    """Sync analytics from LinkedIn"""
    try:
        result = await analytics_service.sync_from_linkedin(current_user["user_id"], db)
        return result
    except Exception as e:
        logger.error(f"Error syncing analytics: {str(e)}")
        raise HTTPException(status_code=500, detail="Failed to sync analytics")
