"""
Message generation routes
"""
import logging
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import get_db
from app.core.security import get_current_user
from app.models.schemas import MessageGenerationRequest, MessageResponse
from app.services.message_service import MessageService

logger = logging.getLogger(__name__)

router = APIRouter()

message_service = MessageService()


@router.post("/generate", response_model=MessageResponse)
async def generate_message(
    request: MessageGenerationRequest,
    current_user: dict = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    """Generate personalized LinkedIn message"""
    try:
        message = await message_service.generate_message(current_user["user_id"], request, db)
        return message
    except Exception as e:
        logger.error(f"Error generating message: {str(e)}")
        raise HTTPException(status_code=500, detail="Failed to generate message")


@router.get("/templates")
async def get_message_templates(
    current_user: dict = Depends(get_current_user),
):
    """Get available message templates"""
    try:
        templates = await message_service.get_message_templates()
        return templates
    except Exception as e:
        logger.error(f"Error fetching templates: {str(e)}")
        raise HTTPException(status_code=500, detail="Failed to fetch templates")


@router.get("/history")
async def get_message_history(
    skip: int = 0,
    limit: int = 20,
    current_user: dict = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    """Get user's message history"""
    try:
        messages = await message_service.get_user_messages(current_user["user_id"], skip, limit, db)
        return messages
    except Exception as e:
        logger.error(f"Error fetching messages: {str(e)}")
        raise HTTPException(status_code=500, detail="Failed to fetch messages")


@router.post("/{message_id}/send")
async def send_message(
    message_id: str,
    current_user: dict = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    """Send a draft message"""
    try:
        result = await message_service.send_message(message_id, db)
        return result
    except Exception as e:
        logger.error(f"Error sending message: {str(e)}")
        raise HTTPException(status_code=500, detail="Failed to send message")


@router.delete("/{message_id}")
async def delete_message(
    message_id: str,
    current_user: dict = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    """Delete a draft message"""
    try:
        result = await message_service.delete_message(message_id, db)
        return result
    except Exception as e:
        logger.error(f"Error deleting message: {str(e)}")
        raise HTTPException(status_code=500, detail="Failed to delete message")
