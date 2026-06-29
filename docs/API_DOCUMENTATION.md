# API Documentation

## Base URL
```
Production: https://api.linkedmind.ai
Development: http://localhost:8000
```

## Authentication

All endpoints except `/api/auth/*` and `/health` require authentication via JWT token.

### Header Format
```
Authorization: Bearer <access_token>
```

## Response Format

All responses follow this format:

### Success Response (2xx)
```json
{
  "data": {...},
  "message": "Success message"
}
```

### Error Response (4xx, 5xx)
```json
{
  "detail": "Error message",
  "error_code": "ERROR_CODE"
}
```

---

## Authentication Endpoints

### Login with Email/Password
```http
POST /api/auth/login
Content-Type: application/json

{
  "email": "user@example.com",
  "password": "password123"
}
```

**Response:**
```json
{
  "access_token": "eyJhbGciOiJIUzI1NiIs...",
  "token_type": "bearer",
  "expires_in": 86400
}
```

### Get LinkedIn OAuth URL
```http
GET /api/auth/linkedin-auth-url
```

**Response:**
```json
{
  "auth_url": "https://www.linkedin.com/oauth/v2/authorization?..."
}
```

### Handle LinkedIn Callback
```http
GET /api/auth/callback?code=<code>&state=<state>
```

**Response:**
```json
{
  "access_token": "eyJhbGciOiJIUzI1NiIs...",
  "token_type": "bearer",
  "expires_in": 86400
}
```

### Get Current User
```http
GET /api/auth/me
Authorization: Bearer <token>
```

**Response:**
```json
{
  "id": "user123",
  "email": "user@example.com",
  "linkedin_id": "linkedin123",
  "first_name": "John",
  "last_name": "Doe",
  "profile_picture_url": "https://...",
  "created_at": "2024-01-01T00:00:00Z"
}
```

### Refresh Token
```http
POST /api/auth/refresh-token
Authorization: Bearer <token>
```

**Response:**
```json
{
  "access_token": "eyJhbGciOiJIUzI1NiIs...",
  "token_type": "bearer",
  "expires_in": 86400
}
```

---

## Profile Endpoints

### Get User Profile
```http
GET /api/profile/me
Authorization: Bearer <token>
```

**Response:**
```json
{
  "id": "profile123",
  "headline": "Software Engineer at Tech Corp",
  "about": "Passionate about AI and machine learning",
  "location": "San Francisco, CA",
  "industry": "Technology",
  "followers_count": 5000,
  "connections_count": 500,
  "writing_style": {
    "tone": "professional",
    "keywords": ["AI", "technology", "innovation"]
  },
  "professional_tone": "Technical yet approachable",
  "interests": ["AI", "Machine Learning", "Startups"],
  "goals": ["Build AI products", "Grow audience"],
  "experiences": [...],
  "educations": [...],
  "skills": [...]
}
```

### Analyze Profile
```http
POST /api/profile/analyze
Authorization: Bearer <token>
```

**Response:**
```json
{
  "status": "analyzed",
  "analysis": {
    "writing_style": {...},
    "professional_tone": "...",
    "key_themes": [...],
    "engagement_patterns": {...}
  }
}
```

### Sync Profile from LinkedIn
```http
POST /api/profile/sync
Authorization: Bearer <token>
```

**Response:**
```json
{
  "status": "synced",
  "profile": {...}
}
```

### Get Profile Insights
```http
GET /api/profile/insights
Authorization: Bearer <token>
```

**Response:**
```json
{
  "writing_style": {...},
  "preferred_topics": ["AI", "Technology"],
  "engagement_data": {...}
}
```

---

## Content Generation Endpoints

### Generate Content
```http
POST /api/content/generate
Authorization: Bearer <token>
Content-Type: application/json

{
  "content_type": "post",
  "topic": "AI in Business",
  "tone": "professional",
  "length": "medium",
  "hashtags": true,
  "with_call_to_action": true
}
```

**Content Types:** `post`, `article`, `carousel`, `poll`
**Tones:** `professional`, `casual`, `funny`, `motivational`
**Lengths:** `short`, `medium`, `long`

**Response:**
```json
{
  "id": "post123",
  "content": "AI is transforming...",
  "content_type": "post",
  "hashtags": ["#AI", "#Technology", "#Innovation"],
  "status": "draft",
  "created_at": "2024-01-15T10:30:00Z"
}
```

### Get Content Feed
```http
GET /api/content/feed?skip=0&limit=20
Authorization: Bearer <token>
```

**Response:**
```json
[
  {
    "id": "post123",
    "content": "...",
    "content_type": "post",
    "hashtags": [...],
    "status": "published",
    "impressions": 1200,
    "likes": 85,
    "comments_count": 12,
    "created_at": "2024-01-15T10:30:00Z"
  }
]
```

### Schedule Post
```http
POST /api/content/schedule
Authorization: Bearer <token>
Content-Type: application/json

{
  "post_id": "post123",
  "scheduled_at": "2024-01-20T09:00:00Z"
}
```

**Response:**
```json
{
  "id": "post123",
  "status": "scheduled",
  "scheduled_at": "2024-01-20T09:00:00Z"
}
```

### Publish Post Immediately
```http
POST /api/content/publish
Authorization: Bearer <token>
Content-Type: application/json

{
  "post_id": "post123"
}
```

**Response:**
```json
{
  "id": "post123",
  "status": "published",
  "linkedin_post_id": "linkedin123",
  "published_at": "2024-01-15T10:35:00Z"
}
```

### Delete Post
```http
DELETE /api/content/post123
Authorization: Bearer <token>
```

**Response:**
```json
{
  "message": "Post deleted successfully"
}
```

---

## Comment Generation Endpoints

### Generate Comment
```http
POST /api/comments/generate
Authorization: Bearer <token>
Content-Type: application/json

{
  "post_url": "https://linkedin.com/feed/update/...",
  "post_content": "The future of AI is...",
  "post_author": "Jane Smith",
  "comment_type": "professional"
}
```

**Comment Types:** `technical`, `professional`, `funny`, `motivational`, `educational`

**Response:**
```json
{
  "id": "comment123",
  "comment_text": "Great insights on...",
  "comment_type": "professional",
  "status": "draft",
  "created_at": "2024-01-15T11:00:00Z"
}
```

### Get Comment History
```http
GET /api/comments/history?skip=0&limit=20
Authorization: Bearer <token>
```

**Response:**
```json
[
  {
    "id": "comment123",
    "comment_text": "...",
    "comment_type": "professional",
    "post_url": "...",
    "post_author": "Jane Smith",
    "status": "posted",
    "created_at": "2024-01-15T11:00:00Z"
  }
]
```

### Post Comment
```http
POST /api/comments/comment123/post
Authorization: Bearer <token>
```

**Response:**
```json
{
  "id": "comment123",
  "status": "posted",
  "linkedin_comment_id": "linkedin123",
  "posted_at": "2024-01-15T11:05:00Z"
}
```

### Delete Comment
```http
DELETE /api/comments/comment123
Authorization: Bearer <token>
```

**Response:**
```json
{
  "message": "Comment deleted successfully"
}
```

---

## Message Generation Endpoints

### Generate Message
```http
POST /api/messages/generate
Authorization: Bearer <token>
Content-Type: application/json

{
  "recipient_id": "recipient123",
  "recipient_name": "John Smith",
  "message_type": "connection_request",
  "context": "Met at TechConf 2024"
}
```

**Message Types:** `connection_request`, `cold_outreach`, `recruiter`, `follow_up`, `investor`, `founder`, `sales`, `thank_you`

**Response:**
```json
{
  "id": "message123",
  "content": "Hi John, I enjoyed...",
  "message_type": "connection_request",
  "recipient_name": "John Smith",
  "status": "draft",
  "created_at": "2024-01-15T12:00:00Z"
}
```

### Get Message Templates
```http
GET /api/messages/templates
Authorization: Bearer <token>
```

**Response:**
```json
{
  "connection_request": {...},
  "cold_outreach": {...},
  "recruiter": {...}
}
```

### Get Message History
```http
GET /api/messages/history?skip=0&limit=20
Authorization: Bearer <token>
```

**Response:**
```json
[
  {
    "id": "message123",
    "content": "...",
    "message_type": "connection_request",
    "recipient_name": "John Smith",
    "status": "sent",
    "created_at": "2024-01-15T12:00:00Z"
  }
]
```

### Send Message
```http
POST /api/messages/message123/send
Authorization: Bearer <token>
```

**Response:**
```json
{
  "id": "message123",
  "status": "sent",
  "linkedin_message_id": "linkedin123",
  "sent_at": "2024-01-15T12:05:00Z"
}
```

---

## Analytics Endpoints

### Get Analytics Summary
```http
GET /api/analytics/summary
Authorization: Bearer <token>
```

**Response:**
```json
{
  "followers_count": 5234,
  "followers_growth": 42,
  "total_impressions": 12450,
  "total_likes": 634,
  "total_comments": 89,
  "total_shares": 23,
  "average_engagement_rate": 0.08
}
```

### Get Analytics History
```http
GET /api/analytics/history?days=30
Authorization: Bearer <token>
```

**Response:**
```json
[
  {
    "id": "analytics123",
    "date": "2024-01-15",
    "followers_count": 5200,
    "engagement_rate": 0.09,
    "impressions": 450,
    "likes": 32,
    "comments_count": 5,
    "shares": 2
  }
]
```

### Get Engagement Metrics
```http
GET /api/analytics/engagement
Authorization: Bearer <token>
```

**Response:**
```json
{
  "engagement_rate": 0.08,
  "avg_likes_per_post": 32,
  "avg_comments_per_post": 5,
  "engagement_by_content_type": {...}
}
```

### Get Best Posting Times
```http
GET /api/analytics/best-times
Authorization: Bearer <token>
```

**Response:**
```json
{
  "best_posting_hour": 9,
  "best_posting_day": "Tuesday",
  "peak_engagement_hours": [9, 12, 18]
}
```

### Sync Analytics from LinkedIn
```http
POST /api/analytics/sync
Authorization: Bearer <token>
```

**Response:**
```json
{
  "status": "synced",
  "last_sync_at": "2024-01-15T14:30:00Z",
  "records_updated": 5
}
```

---

## Scheduler Endpoints

### Queue Posts
```http
POST /api/scheduler/queue
Authorization: Bearer <token>
Content-Type: application/json

{
  "post_ids": ["post123", "post124"],
  "start_time": "2024-01-20T08:00:00Z",
  "end_time": "2024-01-25T18:00:00Z",
  "frequency": "daily"
}
```

**Response:**
```json
{
  "scheduled_count": 2,
  "failed_count": 0,
  "next_publish_time": "2024-01-20T09:00:00Z"
}
```

### Get Schedule
```http
GET /api/scheduler/schedule
Authorization: Bearer <token>
```

**Response:**
```json
{
  "is_running": true,
  "scheduled_posts": 15,
  "next_publish_time": "2024-01-20T09:00:00Z",
  "queue": [...]
}
```

### Start Scheduler
```http
POST /api/scheduler/start
Authorization: Bearer <token>
```

**Response:**
```json
{
  "status": "started",
  "message": "Scheduler started successfully"
}
```

### Stop Scheduler
```http
POST /api/scheduler/stop
Authorization: Bearer <token>
```

**Response:**
```json
{
  "status": "stopped",
  "message": "Scheduler stopped successfully"
}
```

### Get Upcoming Posts
```http
GET /api/scheduler/upcoming
Authorization: Bearer <token>
```

**Response:**
```json
[
  {
    "id": "post123",
    "content": "...",
    "scheduled_at": "2024-01-20T09:00:00Z",
    "status": "scheduled"
  }
]
```

---

## Error Codes

| Code | Status | Description |
|------|--------|-------------|
| UNAUTHORIZED | 401 | Invalid or expired token |
| FORBIDDEN | 403 | Insufficient permissions |
| NOT_FOUND | 404 | Resource not found |
| CONFLICT | 409 | Resource already exists |
| INVALID_REQUEST | 400 | Invalid request parameters |
| SERVER_ERROR | 500 | Internal server error |
| RATE_LIMITED | 429 | Too many requests |

---

## Rate Limiting

- **Limit:** 100 requests per minute per IP
- **Headers:**
  - `X-RateLimit-Limit`: 100
  - `X-RateLimit-Remaining`: remaining requests
  - `X-RateLimit-Reset`: reset timestamp

---

## Webhooks (Future)

Subscribe to events:
- `post.published`
- `comment.posted`
- `message.sent`
- `analytics.updated`

## Examples

### Using cURL
```bash
# Login
curl -X POST http://localhost:8000/api/auth/login \
  -H "Content-Type: application/json" \
  -d '{"email":"user@example.com","password":"password123"}'

# Generate content
curl -X POST http://localhost:8000/api/content/generate \
  -H "Authorization: Bearer <token>" \
  -H "Content-Type: application/json" \
  -d '{
    "content_type": "post",
    "topic": "AI in Business",
    "tone": "professional"
  }'
```

### Using Python (requests)
```python
import requests

# Login
response = requests.post(
    "http://localhost:8000/api/auth/login",
    json={"email": "user@example.com", "password": "password123"}
)
token = response.json()["access_token"]

# Generate content
headers = {"Authorization": f"Bearer {token}"}
response = requests.post(
    "http://localhost:8000/api/content/generate",
    headers=headers,
    json={
        "content_type": "post",
        "topic": "AI in Business",
        "tone": "professional"
    }
)
print(response.json())
```

### Using JavaScript (fetch)
```javascript
// Login
const loginResponse = await fetch('http://localhost:8000/api/auth/login', {
  method: 'POST',
  headers: { 'Content-Type': 'application/json' },
  body: JSON.stringify({
    email: 'user@example.com',
    password: 'password123'
  })
});
const { access_token } = await loginResponse.json();

// Generate content
const response = await fetch('http://localhost:8000/api/content/generate', {
  method: 'POST',
  headers: {
    'Authorization': `Bearer ${access_token}`,
    'Content-Type': 'application/json'
  },
  body: JSON.stringify({
    content_type: 'post',
    topic: 'AI in Business',
    tone: 'professional'
  })
});
const data = await response.json();
console.log(data);
```
