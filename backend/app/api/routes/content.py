"""
Content generation routes
"""
import logging
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import get_db
from app.core.security import get_current_user
from app.models.schemas import ContentGenerationRequest, ContentResponse, PostScheduleRequest, PostPublishRequest
from app.services.content_service import ContentService

logger = logging.getLogger(__name__)

router = APIRouter()

content_service = ContentService()


@router.post("/generate", response_model=ContentResponse)
async def generate_content(
    request: ContentGenerationRequest,
    current_user: dict = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    """Generate LinkedIn content"""
    try:
        content = await content_service.generate_content(current_user["user_id"], request, db)
        return content
    except Exception as e:
        logger.error(f"Error generating content: {str(e)}")
        raise HTTPException(status_code=500, detail="Failed to generate content")


@router.get("/feed")
async def get_content_feed(
    skip: int = 0,
    limit: int = 20,
    current_user: dict = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    """Get user's generated content"""
    try:
        posts = await content_service.get_user_posts(current_user["user_id"], skip, limit, db)
        return posts
    except Exception as e:
        logger.error(f"Error fetching content: {str(e)}")
        raise HTTPException(status_code=500, detail="Failed to fetch content")


@router.post("/schedule")
async def schedule_post(
    request: PostScheduleRequest,
    current_user: dict = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    """Schedule post for publishing"""
    try:
        result = await content_service.schedule_post(request.post_id, request.scheduled_at, db)
        return result
    except Exception as e:
        logger.error(f"Error scheduling post: {str(e)}")
        raise HTTPException(status_code=500, detail="Failed to schedule post")


@router.post("/publish")
async def publish_post(
    request: PostPublishRequest,
    current_user: dict = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    """Publish post immediately"""
    try:
        result = await content_service.publish_post(request.post_id, db)
        return result
    except Exception as e:
        logger.error(f"Error publishing post: {str(e)}")
        raise HTTPException(status_code=500, detail="Failed to publish post")


@router.delete("/{post_id}")
async def delete_post(
    post_id: str,
    current_user: dict = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    """Delete a draft post"""
    try:
        result = await content_service.delete_post(post_id, db)
        return result
    except Exception as e:
        logger.error(f"Error deleting post: {str(e)}")
        raise HTTPException(status_code=500, detail="Failed to delete post")
