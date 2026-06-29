"""
Comment generation routes
"""
import logging
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import get_db
from app.core.security import get_current_user
from app.models.schemas import CommentGenerationRequest, CommentResponse
from app.services.comment_service import CommentService

logger = logging.getLogger(__name__)

router = APIRouter()

comment_service = CommentService()


@router.post("/generate", response_model=CommentResponse)
async def generate_comment(
    request: CommentGenerationRequest,
    current_user: dict = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    """Generate intelligent comment for a LinkedIn post"""
    try:
        comment = await comment_service.generate_comment(current_user["user_id"], request, db)
        return comment
    except Exception as e:
        logger.error(f"Error generating comment: {str(e)}")
        raise HTTPException(status_code=500, detail="Failed to generate comment")


@router.get("/history")
async def get_comment_history(
    skip: int = 0,
    limit: int = 20,
    current_user: dict = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    """Get user's comment history"""
    try:
        comments = await comment_service.get_user_comments(current_user["user_id"], skip, limit, db)
        return comments
    except Exception as e:
        logger.error(f"Error fetching comments: {str(e)}")
        raise HTTPException(status_code=500, detail="Failed to fetch comments")


@router.post("/{comment_id}/post")
async def post_comment(
    comment_id: str,
    current_user: dict = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    """Post a draft comment to LinkedIn"""
    try:
        result = await comment_service.post_comment(comment_id, db)
        return result
    except Exception as e:
        logger.error(f"Error posting comment: {str(e)}")
        raise HTTPException(status_code=500, detail="Failed to post comment")


@router.delete("/{comment_id}")
async def delete_comment(
    comment_id: str,
    current_user: dict = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    """Delete a draft comment"""
    try:
        result = await comment_service.delete_comment(comment_id, db)
        return result
    except Exception as e:
        logger.error(f"Error deleting comment: {str(e)}")
        raise HTTPException(status_code=500, detail="Failed to delete comment")
