"""
Pydantic schemas for API request/response validation
"""
from typing import Optional, List
from datetime import datetime
from pydantic import BaseModel, EmailStr, Field


# Auth Schemas
class LoginRequest(BaseModel):
    email: EmailStr
    password: str


class TokenResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"
    expires_in: int


# User Schemas
class UserBase(BaseModel):
    email: EmailStr
    first_name: str
    last_name: str


class UserCreate(UserBase):
    password: str


class UserResponse(UserBase):
    id: str
    linkedin_id: Optional[str] = None
    created_at: datetime
    
    class Config:
        from_attributes = True


# Profile Schemas
class ExperienceResponse(BaseModel):
    id: str
    title: str
    company: str
    start_date: str
    end_date: Optional[str] = None
    is_current: bool
    
    class Config:
        from_attributes = True


class EducationResponse(BaseModel):
    id: str
    school: str
    degree: str
    field_of_study: str
    
    class Config:
        from_attributes = True


class SkillResponse(BaseModel):
    id: str
    name: str
    endorsements: int
    
    class Config:
        from_attributes = True


class ProfileResponse(BaseModel):
    id: str
    headline: Optional[str] = None
    about: Optional[str] = None
    location: Optional[str] = None
    industry: Optional[str] = None
    followers_count: int
    connections_count: int
    writing_style: Optional[dict] = None
    professional_tone: Optional[str] = None
    interests: Optional[List[str]] = None
    goals: Optional[List[str]] = None
    
    experiences: List[ExperienceResponse] = []
    educations: List[EducationResponse] = []
    skills: List[SkillResponse] = []
    
    class Config:
        from_attributes = True


# Content Generation Schemas
class ContentGenerationRequest(BaseModel):
    content_type: str = Field(..., description="Type of content: post, article, carousel, poll, etc.")
    topic: Optional[str] = None
    tone: Optional[str] = "professional"  # professional, casual, funny, motivational
    length: Optional[str] = "medium"  # short, medium, long
    hashtags: Optional[bool] = True
    with_call_to_action: Optional[bool] = True


class ContentResponse(BaseModel):
    id: str
    content: str
    content_type: str
    hashtags: List[str]
    status: str
    created_at: datetime
    
    class Config:
        from_attributes = True


class PostScheduleRequest(BaseModel):
    post_id: str
    scheduled_at: datetime


class PostPublishRequest(BaseModel):
    post_id: str


# Comment Generation Schemas
class CommentGenerationRequest(BaseModel):
    post_url: str
    post_content: str
    post_author: str
    comment_type: str = "professional"  # technical, professional, funny, motivational, educational


class CommentResponse(BaseModel):
    id: str
    comment_text: str
    comment_type: str
    status: str
    created_at: datetime
    
    class Config:
        from_attributes = True


# Message Generation Schemas
class MessageGenerationRequest(BaseModel):
    recipient_id: str
    recipient_name: str
    message_type: str  # connection_request, cold_outreach, recruiter, etc.
    context: Optional[str] = None


class MessageResponse(BaseModel):
    id: str
    content: str
    message_type: str
    recipient_name: str
    status: str
    created_at: datetime
    
    class Config:
        from_attributes = True


# Analytics Schemas
class AnalyticsResponse(BaseModel):
    id: str
    date: str
    followers_count: int
    engagement_rate: float
    impressions: int
    likes: int
    comments_count: int
    shares: int
    best_posting_hour: Optional[int] = None
    best_performing_hashtags: Optional[List[str]] = None
    
    class Config:
        from_attributes = True


# Scheduler Schemas
class SchedulerRequest(BaseModel):
    post_ids: List[str]
    start_time: datetime
    end_time: datetime
    frequency: Optional[str] = "daily"  # daily, weekly, custom


class SchedulerResponse(BaseModel):
    scheduled_count: int
    failed_count: int
    next_publish_time: datetime
