# Entity Relationship Diagram (ER Diagram)

## Database Schema

```
┌──────────────────────────────────────────────────────────────────────────────┐
│                             DATABASE ENTITIES                                 │
└──────────────────────────────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────────────────────────────┐
│ USERS                                                                         │
├─────────────────────────────────────────────────────────────────────────────┤
│ PK: id (String)                                                              │
│ UNIQUE: email (String)                                                       │
│ UNIQUE: linkedin_id (String)                                                 │
│ linkedin_access_token (Text, Encrypted)                                      │
│ linkedin_refresh_token (Text, Encrypted, Nullable)                           │
│ linkedin_token_expires_at (DateTime, Nullable)                               │
│ first_name (String)                                                          │
│ last_name (String)                                                           │
│ profile_picture_url (String, Nullable)                                       │
│ created_at (DateTime)                                                        │
│ updated_at (DateTime)                                                        │
│ last_login (DateTime, Nullable)                                              │
└─────────────────────────────────────────────────────────────────────────────┘
       │
       │ 1:1 (User has one or more Profiles)
       │
       ├──────────────┬──────────────┬──────────────┬──────────────┐
       │              │              │              │              │
       ▼              ▼              ▼              ▼              ▼
┌──────────────┐ ┌──────────────┐ ┌──────────────┐ ┌──────────────┐ ┌──────────────┐
│ PROFILES     │ │ POSTS        │ │ COMMENTS     │ │ MESSAGES     │ │ ANALYTICS    │
├──────────────┤ ├──────────────┤ ├──────────────┤ ├──────────────┤ ├──────────────┤
│ PK: id       │ │ PK: id       │ │ PK: id       │ │ PK: id       │ │ PK: id       │
│ FK: user_id  │ │ FK: user_id  │ │ FK: user_id  │ │ FK: user_id  │ │ FK: user_id  │
│              │ │              │ │              │ │              │ │ date (String)│
│ headline     │ │ content      │ │ post_url     │ │ recipient_id │ │              │
│ about        │ │ content_type │ │ post_author  │ │ recipient_   │ │ followers_   │
│ profile_url  │ │ hashtags     │ │ original_    │ │ name         │ │ count        │
│ industry     │ │ mentions     │ │ post_        │ │ subject      │ │ engagement_  │
│ location     │ │ media_urls   │ │ content      │ │ content      │ │ rate         │
│ followers_   │ │ status       │ │ comment_text │ │ message_type │ │ impressions  │
│ count        │ │ linkedin_    │ │ comment_type │ │ personali-   │ │ likes        │
│ connections_ │ │ post_id      │ │ linkedin_    │ │ zation_data  │ │ comments_    │
│ count        │ │ generated_   │ │ comment_id   │ │ linkedin_    │ │ count        │
│              │ │ by_agent     │ │ status       │ │ message_id   │ │ shares       │
│ writing_     │ │ generation_  │ │ posted_at    │ │ status       │ │              │
│ style (JSON) │ │ prompt       │ │ engagement   │ │ sent_at      │ │ best_posting_│
│ professional │ │ scheduled_at │ │              │ │ replied_at   │ │ hour         │
│ _tone        │ │ published_at │ │              │ │              │ │ best_        │
│ interests    │ │ impressions  │ │              │ │              │ │ performing_  │
│ (JSON)       │ │ likes        │ │              │ │              │ │ hashtags     │
│ goals (JSON) │ │ comments_    │ │              │ │              │ │ (JSON)       │
│              │ │ count        │ │              │ │              │ │              │
│ embeddings_  │ │ shares       │ │              │ │              │ │              │
│ metadata     │ │ created_at   │ │              │ │              │ │              │
│ (JSON)       │ │ updated_at   │ │              │ │              │ │              │
│              │ │              │ │              │ │              │ │              │
│ created_at   │ │              │ │              │ │              │ │ created_at   │
│ updated_at   │ │              │ │              │ │              │ │              │
│ analyzed_at  │ │              │ │              │ │              │ │              │
└──────────────┘ └──────────────┘ └──────────────┘ └──────────────┘ └──────────────┘
       │
       │ 1:N (Profile has many Experiences, Educations, Skills, Recommendations)
       │
       ├──────────────┬──────────────┬──────────────┐
       │              │              │              │
       ▼              ▼              ▼              ▼
┌──────────────┐ ┌──────────────┐ ┌──────────────┐ ┌──────────────────┐
│ EXPERIENCES  │ │ EDUCATIONS   │ │ SKILLS       │ │ RECOMMENDATIONS  │
├──────────────┤ ├──────────────┤ ├──────────────┤ ├──────────────────┤
│ PK: id       │ │ PK: id       │ │ PK: id       │ │ PK: id           │
│ FK: profile_ │ │ FK: profile_ │ │ FK: profile_ │ │ FK: profile_id   │
│ id           │ │ id           │ │ id           │ │                  │
│              │ │              │ │              │ │ from_user_name   │
│ title        │ │ school       │ │ name         │ │ text             │
│ company      │ │ degree       │ │ endorsements │ │ created_at       │
│ description  │ │ field_of_    │ │              │ │                  │
│ location     │ │ study        │ │              │ │                  │
│ start_date   │ │ start_date   │ │              │ │                  │
│ end_date     │ │ end_date     │ │              │ │                  │
│ is_current   │ │              │ │              │ │                  │
│ created_at   │ │              │ │              │ │                  │
└──────────────┘ └──────────────┘ └──────────────┘ └──────────────────┘


┌──────────────────────────────────────────────────────────────────────────────┐
│ MEMORY                                                                        │
├──────────────────────────────────────────────────────────────────────────────┤
│ PK: id (String)                                                              │
│ FK: user_id (String)                                                         │
│ memory_type (String) - writing_style, topic, hashtag, posting_time, etc.    │
│ content (JSON) - Stored memory data                                          │
│ frequency (Integer) - How often this memory is used                          │
│ effectiveness_score (Float) - 0-1.0 rating                                   │
│ created_at (DateTime)                                                        │
│ updated_at (DateTime)                                                        │
└──────────────────────────────────────────────────────────────────────────────┘
```

## Relationships Summary

| Entity | Relationship | Entity | Cardinality |
|--------|-------------|--------|------------|
| users | creates | profiles | 1:1 |
| users | generates | posts | 1:N |
| users | creates | comments | 1:N |
| users | writes | messages | 1:N |
| users | has | analytics | 1:N |
| users | stores | memory | 1:N |
| profiles | has | experiences | 1:N |
| profiles | has | educations | 1:N |
| profiles | has | skills | 1:N |
| profiles | receives | recommendations | 1:N |

## Table Descriptions

### users
Central user account table. Stores user information and LinkedIn OAuth credentials.
- Primary key: `id`
- Indexed: `email`, `linkedin_id`
- Encrypts sensitive fields: `linkedin_access_token`, `linkedin_refresh_token`

### profiles
LinkedIn profile data and analysis results.
- Primary key: `id`
- Foreign key: `user_id` references `users.id`
- Stores extracted profile insights: writing style, tone, interests, goals
- Stores embeddings metadata for vector search

### experiences
Work experience history from LinkedIn profile.
- Primary key: `id`
- Foreign key: `profile_id` references `profiles.id`

### educations
Education history from LinkedIn profile.
- Primary key: `id`
- Foreign key: `profile_id` references `profiles.id`

### skills
Professional skills with endorsement counts.
- Primary key: `id`
- Foreign key: `profile_id` references `profiles.id`

### recommendations
LinkedIn recommendations received.
- Primary key: `id`
- Foreign key: `profile_id` references `profiles.id`

### posts
Generated or scheduled LinkedIn posts.
- Primary key: `id`
- Foreign key: `user_id` references `users.id`
- Indexed: `user_id`, `status`
- Tracks: status (draft/scheduled/published/failed), metrics (impressions, likes, comments, shares)

### comments
Generated LinkedIn comments.
- Primary key: `id`
- Foreign key: `user_id` references `users.id`
- Tracks: comment type, post URL, generation context
- Can have multiple comment types for same post

### messages
Generated LinkedIn messages.
- Primary key: `id`
- Foreign key: `user_id` references `users.id`
- Tracks: message type, recipient info, personalization data
- Supports multiple message types

### analytics
Daily analytics metrics.
- Primary key: `id`
- Foreign key: `user_id` references `users.id`
- Unique constraint: `(user_id, date)` - one record per day per user
- Tracks: impressions, engagement rate, follower changes

### memory
User behavioral and preference memory.
- Primary key: `id`
- Foreign key: `user_id` references `users.id`
- Stores: writing style patterns, favorite topics, preferred hashtags, best posting times
- Tracks effectiveness for ML optimization

## Indexing Strategy

```sql
-- Performance Indexes
CREATE INDEX idx_users_email ON users(email);
CREATE INDEX idx_users_linkedin_id ON users(linkedin_id);
CREATE INDEX idx_profiles_user_id ON profiles(user_id);
CREATE INDEX idx_posts_user_id ON posts(user_id);
CREATE INDEX idx_posts_status ON posts(status);
CREATE INDEX idx_posts_scheduled_at ON posts(scheduled_at) WHERE status = 'scheduled';
CREATE INDEX idx_posts_published_at ON posts(published_at);
CREATE INDEX idx_comments_user_id ON comments(user_id);
CREATE INDEX idx_messages_user_id ON messages(user_id);
CREATE INDEX idx_analytics_user_date ON analytics(user_id, date);
CREATE INDEX idx_memory_user_type ON memory(user_id, memory_type);

-- Full-text search indexes (for future enhancement)
CREATE INDEX idx_posts_content_search ON posts USING GIN(to_tsvector('english', content));
```

## Partitioning Strategy

For large-scale deployments, consider partitioning by date:

```sql
-- Partition posts by month
CREATE TABLE posts_2024_01 PARTITION OF posts
  FOR VALUES FROM ('2024-01-01') TO ('2024-02-01');

-- Partition analytics by month
CREATE TABLE analytics_2024_01 PARTITION OF analytics
  FOR VALUES FROM ('2024-01-01') TO ('2024-02-01');
```

## Archival Strategy

Keep only 1 year of analytics data:
```sql
DELETE FROM analytics 
WHERE date < CURRENT_DATE - INTERVAL '1 year';
```

## Backup Strategy

- Daily full backups
- Hourly incremental backups
- 30-day retention period
- Cross-region replication
