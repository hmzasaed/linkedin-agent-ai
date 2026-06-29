"""
Database migration 001 - Initial schema
"""
from alembic import op
import sqlalchemy as sa
from datetime import datetime


def upgrade() -> None:
    """Upgrade database schema"""
    
    # Create users table
    op.create_table(
        'users',
        sa.Column('id', sa.String(), nullable=False),
        sa.Column('email', sa.String(), nullable=False),
        sa.Column('linkedin_id', sa.String(), nullable=False),
        sa.Column('linkedin_access_token', sa.Text(), nullable=True),
        sa.Column('linkedin_refresh_token', sa.Text(), nullable=True),
        sa.Column('linkedin_token_expires_at', sa.DateTime(), nullable=True),
        sa.Column('first_name', sa.String(), nullable=True),
        sa.Column('last_name', sa.String(), nullable=True),
        sa.Column('profile_picture_url', sa.String(), nullable=True),
        sa.Column('created_at', sa.DateTime(), nullable=False, default=datetime.utcnow),
        sa.Column('updated_at', sa.DateTime(), nullable=False, default=datetime.utcnow),
        sa.Column('last_login', sa.DateTime(), nullable=True),
        sa.PrimaryKeyConstraint('id'),
        sa.UniqueConstraint('email', name='uq_users_email'),
        sa.UniqueConstraint('linkedin_id', name='uq_users_linkedin_id'),
    )
    op.create_index('idx_users_email', 'users', ['email'])
    op.create_index('idx_users_linkedin_id', 'users', ['linkedin_id'])
    
    # Create profiles table
    op.create_table(
        'profiles',
        sa.Column('id', sa.String(), nullable=False),
        sa.Column('user_id', sa.String(), nullable=False),
        sa.Column('headline', sa.String(), nullable=True),
        sa.Column('about', sa.Text(), nullable=True),
        sa.Column('profile_url', sa.String(), nullable=False),
        sa.Column('industry', sa.String(), nullable=True),
        sa.Column('location', sa.String(), nullable=True),
        sa.Column('followers_count', sa.Integer(), nullable=False, default=0),
        sa.Column('connections_count', sa.Integer(), nullable=False, default=0),
        sa.Column('writing_style', sa.JSON(), nullable=True),
        sa.Column('professional_tone', sa.String(), nullable=True),
        sa.Column('interests', sa.JSON(), nullable=True),
        sa.Column('goals', sa.JSON(), nullable=True),
        sa.Column('embeddings_metadata', sa.JSON(), nullable=True),
        sa.Column('created_at', sa.DateTime(), nullable=False, default=datetime.utcnow),
        sa.Column('updated_at', sa.DateTime(), nullable=False, default=datetime.utcnow),
        sa.Column('analyzed_at', sa.DateTime(), nullable=True),
        sa.ForeignKeyConstraint(['user_id'], ['users.id'], ),
        sa.PrimaryKeyConstraint('id'),
    )
    op.create_index('idx_profiles_user_id', 'profiles', ['user_id'])
    
    # Create posts table
    op.create_table(
        'posts',
        sa.Column('id', sa.String(), nullable=False),
        sa.Column('user_id', sa.String(), nullable=False),
        sa.Column('content', sa.Text(), nullable=False),
        sa.Column('content_type', sa.String(), nullable=False),
        sa.Column('hashtags', sa.JSON(), nullable=False),
        sa.Column('mentions', sa.JSON(), nullable=True),
        sa.Column('media_urls', sa.JSON(), nullable=True),
        sa.Column('status', sa.String(), nullable=False, default='draft'),
        sa.Column('linkedin_post_id', sa.String(), nullable=True),
        sa.Column('generated_by_agent', sa.Boolean(), nullable=False, default=True),
        sa.Column('generation_prompt', sa.Text(), nullable=True),
        sa.Column('scheduled_at', sa.DateTime(), nullable=True),
        sa.Column('published_at', sa.DateTime(), nullable=True),
        sa.Column('impressions', sa.Integer(), nullable=False, default=0),
        sa.Column('likes', sa.Integer(), nullable=False, default=0),
        sa.Column('comments_count', sa.Integer(), nullable=False, default=0),
        sa.Column('shares', sa.Integer(), nullable=False, default=0),
        sa.Column('created_at', sa.DateTime(), nullable=False, default=datetime.utcnow),
        sa.Column('updated_at', sa.DateTime(), nullable=False, default=datetime.utcnow),
        sa.ForeignKeyConstraint(['user_id'], ['users.id'], ),
        sa.PrimaryKeyConstraint('id'),
    )
    op.create_index('idx_posts_user_id', 'posts', ['user_id'])
    op.create_index('idx_posts_status', 'posts', ['status'])


def downgrade() -> None:
    """Downgrade database schema"""
    op.drop_table('posts')
    op.drop_table('profiles')
    op.drop_table('users')
