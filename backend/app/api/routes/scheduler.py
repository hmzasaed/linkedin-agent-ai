"""
Scheduler routes
"""
import logging
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import get_db
from app.core.security import get_current_user
from app.models.schemas import SchedulerRequest, SchedulerResponse
from app.services.scheduler_service import SchedulerService

logger = logging.getLogger(__name__)

router = APIRouter()

scheduler_service = SchedulerService()


@router.post("/queue", response_model=SchedulerResponse)
async def queue_posts(
    request: SchedulerRequest,
    current_user: dict = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    """Queue posts for scheduling"""
    try:
        result = await scheduler_service.queue_posts(current_user["user_id"], request, db)
        return result
    except Exception as e:
        logger.error(f"Error queueing posts: {str(e)}")
        raise HTTPException(status_code=500, detail="Failed to queue posts")


@router.get("/schedule")
async def get_schedule(
    current_user: dict = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    """Get user's posting schedule"""
    try:
        schedule = await scheduler_service.get_schedule(current_user["user_id"], db)
        return schedule
    except Exception as e:
        logger.error(f"Error fetching schedule: {str(e)}")
        raise HTTPException(status_code=500, detail="Failed to fetch schedule")


@router.post("/start")
async def start_scheduler(
    current_user: dict = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    """Start the scheduler"""
    try:
        result = await scheduler_service.start_scheduler(current_user["user_id"])
        return result
    except Exception as e:
        logger.error(f"Error starting scheduler: {str(e)}")
        raise HTTPException(status_code=500, detail="Failed to start scheduler")


@router.post("/stop")
async def stop_scheduler(
    current_user: dict = Depends(get_current_user),
):
    """Stop the scheduler"""
    try:
        result = await scheduler_service.stop_scheduler(current_user["user_id"])
        return result
    except Exception as e:
        logger.error(f"Error stopping scheduler: {str(e)}")
        raise HTTPException(status_code=500, detail="Failed to stop scheduler")


@router.get("/upcoming")
async def get_upcoming_posts(
    current_user: dict = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    """Get upcoming scheduled posts"""
    try:
        posts = await scheduler_service.get_upcoming_posts(current_user["user_id"], db)
        return posts
    except Exception as e:
        logger.error(f"Error fetching upcoming posts: {str(e)}")
        raise HTTPException(status_code=500, detail="Failed to fetch upcoming posts")
