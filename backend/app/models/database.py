"""
Database models for LinkedMind AI
"""
from datetime import datetime
from typing import Optional

from sqlalchemy import Column, String, Integer, Text, DateTime, Boolean, Float, ForeignKey, JSON, UniqueConstraint
from sqlalchemy.orm import relationship

from app.core.database import Base


class User(Base):
    """User model"""
    __tablename__ = "users"
    
    id = Column(String, primary_key=True, index=True)
    email = Column(String, unique=True, index=True)
    linkedin_id = Column(String, unique=True, index=True)
    linkedin_access_token = Column(Text)  # Encrypted
    linkedin_refresh_token = Column(Text, nullable=True)  # Encrypted
    linkedin_token_expires_at = Column(DateTime, nullable=True)
    
    first_name = Column(String)
    last_name = Column(String)
    profile_picture_url = Column(String, nullable=True)
    
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    last_login = Column(DateTime, nullable=True)
    
    # Relationships
    profiles = relationship("Profile", back_populates="user")
    posts = relationship("Post", back_populates="user")
    comments = relationship("Comment", back_populates="user")
    messages = relationship("Message", back_populates="user")
    analytics = relationship("Analytics", back_populates="user")
    memories = relationship("Memory", back_populates="user")


class Profile(Base):
    """LinkedIn profile data"""
    __tablename__ = "profiles"
    
    id = Column(String, primary_key=True, index=True)
    user_id = Column(String, ForeignKey("users.id"), index=True)
    
    headline = Column(String, nullable=True)
    about = Column(Text, nullable=True)
    profile_url = Column(String)
    
    # Parsed data
    industry = Column(String, nullable=True)
    location = Column(String, nullable=True)
    followers_count = Column(Integer, default=0)
    connections_count = Column(Integer, default=0)
    
    # Extracted insights
    writing_style = Column(JSON, nullable=True)
    professional_tone = Column(String, nullable=True)
    interests = Column(JSON, nullable=True)
    goals = Column(JSON, nullable=True)
    
    # Embeddings (stored as JSON for simplicity, ideally in vector DB)
    embeddings_metadata = Column(JSON, nullable=True)
    
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    analyzed_at = Column(DateTime, nullable=True)
    
    # Relationships
    user = relationship("User", back_populates="profiles")
    experiences = relationship("Experience", back_populates="profile")
    educations = relationship("Education", back_populates="profile")
    skills = relationship("Skill", back_populates="profile")
    recommendations = relationship("Recommendation", back_populates="profile")


class Experience(Base):
    """User work experience"""
    __tablename__ = "experiences"
    
    id = Column(String, primary_key=True, index=True)
    profile_id = Column(String, ForeignKey("profiles.id"), index=True)
    
    title = Column(String)
    company = Column(String)
    description = Column(Text, nullable=True)
    location = Column(String, nullable=True)
    
    start_date = Column(String)
    end_date = Column(String, nullable=True)
    is_current = Column(Boolean, default=False)
    
    created_at = Column(DateTime, default=datetime.utcnow)
    
    # Relationships
    profile = relationship("Profile", back_populates="experiences")


class Education(Base):
    """User education"""
    __tablename__ = "educations"
    
    id = Column(String, primary_key=True, index=True)
    profile_id = Column(String, ForeignKey("profiles.id"), index=True)
    
    school = Column(String)
    degree = Column(String)
    field_of_study = Column(String)
    start_date = Column(String, nullable=True)
    end_date = Column(String, nullable=True)
    
    created_at = Column(DateTime, default=datetime.utcnow)
    
    # Relationships
    profile = relationship("Profile", back_populates="educations")


class Skill(Base):
    """User skills"""
    __tablename__ = "skills"
    
    id = Column(String, primary_key=True, index=True)
    profile_id = Column(String, ForeignKey("profiles.id"), index=True)
    
    name = Column(String)
    endorsements = Column(Integer, default=0)
    
    created_at = Column(DateTime, default=datetime.utcnow)
    
    # Relationships
    profile = relationship("Profile", back_populates="skills")


class Recommendation(Base):
    """User recommendations"""
    __tablename__ = "recommendations"
    
    id = Column(String, primary_key=True, index=True)
    profile_id = Column(String, ForeignKey("profiles.id"), index=True)
    
    from_user_name = Column(String)
    text = Column(Text)
    
    created_at = Column(DateTime, default=datetime.utcnow)
    
    # Relationships
    profile = relationship("Profile", back_populates="recommendations")


class Post(Base):
    """Generated or scheduled LinkedIn posts"""
    __tablename__ = "posts"
    
    id = Column(String, primary_key=True, index=True)
    user_id = Column(String, ForeignKey("users.id"), index=True)
    
    content = Column(Text)
    content_type = Column(String)  # text, carousel, article, poll, etc.
    
    hashtags = Column(JSON)
    mentions = Column(JSON, nullable=True)
    media_urls = Column(JSON, nullable=True)
    
    # Status
    status = Column(String, default="draft")  # draft, scheduled, published, failed
    linkedin_post_id = Column(String, nullable=True, unique=True)
    
    # Generation metadata
    generated_by_agent = Column(Boolean, default=True)
    generation_prompt = Column(Text, nullable=True)
    
    # Scheduling
    scheduled_at = Column(DateTime, nullable=True)
    published_at = Column(DateTime, nullable=True)
    
    # Analytics
    impressions = Column(Integer, default=0)
    likes = Column(Integer, default=0)
    comments_count = Column(Integer, default=0)
    shares = Column(Integer, default=0)
    
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Relationships
    user = relationship("User", back_populates="posts")


class Comment(Base):
    """Generated LinkedIn comments"""
    __tablename__ = "comments"
    
    id = Column(String, primary_key=True, index=True)
    user_id = Column(String, ForeignKey("users.id"), index=True)
    
    post_url = Column(String)
    post_author = Column(String)
    original_post_content = Column(Text)
    
    comment_text = Column(Text)
    comment_type = Column(String)  # technical, professional, funny, motivational, educational
    
    linkedin_comment_id = Column(String, nullable=True)
    status = Column(String, default="draft")  # draft, posted, failed
    
    posted_at = Column(DateTime, nullable=True)
    engagement = Column(Integer, default=0)
    
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Relationships
    user = relationship("User", back_populates="comments")


class Message(Base):
    """Generated LinkedIn messages"""
    __tablename__ = "messages"
    
    id = Column(String, primary_key=True, index=True)
    user_id = Column(String, ForeignKey("users.id"), index=True)
    
    recipient_id = Column(String)
    recipient_name = Column(String)
    recipient_profile_url = Column(String, nullable=True)
    
    subject = Column(String, nullable=True)
    content = Column(Text)
    message_type = Column(String)  # connection_request, cold_outreach, recruiter, follow_up, investor, founder, sales, thank_you
    
    personalization_data = Column(JSON, nullable=True)
    
    linkedin_message_id = Column(String, nullable=True)
    status = Column(String, default="draft")  # draft, sent, failed
    
    sent_at = Column(DateTime, nullable=True)
    replied_at = Column(DateTime, nullable=True)
    
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Relationships
    user = relationship("User", back_populates="messages")


class Analytics(Base):
    """LinkedIn analytics and metrics"""
    __tablename__ = "analytics"
    
    id = Column(String, primary_key=True, index=True)
    user_id = Column(String, ForeignKey("users.id"), index=True)
    
    date = Column(String, index=True)
    
    followers_count = Column(Integer, default=0)
    engagement_rate = Column(Float, default=0.0)
    impressions = Column(Integer, default=0)
    likes = Column(Integer, default=0)
    comments_count = Column(Integer, default=0)
    shares = Column(Integer, default=0)
    
    best_posting_hour = Column(Integer, nullable=True)
    best_performing_hashtags = Column(JSON, nullable=True)
    
    created_at = Column(DateTime, default=datetime.utcnow)
    
    # Relationships
    user = relationship("User", back_populates="analytics")
    
    __table_args__ = (
        UniqueConstraint('user_id', 'date', name='uq_user_date'),
    )


class Memory(Base):
    """User behavioral and preference memory"""
    __tablename__ = "memory"
    
    id = Column(String, primary_key=True, index=True)
    user_id = Column(String, ForeignKey("users.id"), index=True)
    
    memory_type = Column(String)  # writing_style, topic, hashtag, posting_time, successful_post, etc.
    content = Column(JSON)
    
    frequency = Column(Integer, default=1)
    effectiveness_score = Column(Float, default=0.0)  # 0-1.0
    
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Relationships
    user = relationship("User", back_populates="memories")
