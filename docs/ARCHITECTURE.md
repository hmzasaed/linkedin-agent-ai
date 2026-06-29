# Architecture Overview

## System Architecture

```
┌─────────────────────────────────────────────────────────────────┐
│                        CDN (Cloudflare)                          │
└────────────────────────┬────────────────────────────────────────┘
                         │
┌─────────────────────────────────────────────────────────────────┐
│                    Reverse Proxy (Nginx)                         │
│                    Load Balancer                                 │
└────┬──────────────────────────┬──────────────────────────────────┘
     │                          │
┌────▼──────────┐      ┌───────▼───────────┐
│  Frontend     │      │    Backend API    │
│  Next.js      │      │    FastAPI        │
│  Port: 3000   │      │    Port: 8000     │
│               │      │                   │
│ • React 18    │      │ • LangGraph       │
│ • Tailwind    │      │ • LangChain       │
│ • Zustand     │      │ • OpenAI GPT-4    │
│ • TypeScript  │      │ • SQLAlchemy ORM  │
└───────────────┘      └────────┬──────────┘
                                 │
        ┌────────────────────────┼────────────────────────┐
        │                        │                        │
┌───────▼──────────┐   ┌────────▼────────┐   ┌──────────▼──────┐
│   PostgreSQL     │   │    Redis        │   │   Qdrant        │
│   Port: 5432     │   │   Port: 6379    │   │   Port: 6333    │
│                  │   │                 │   │                 │
│ • User data      │   │ • Session cache │   │ • Embeddings    │
│ • Profiles       │   │ • Job queue     │   │ • Vector DB     │
│ • Posts          │   │ • Rate limits   │   │ • Semantic search
│ • Analytics      │   │ • Auth tokens   │   │ • RAG storage   │
└──────────────────┘   └─────────────────┘   └─────────────────┘
```

## Component Architecture

### Frontend Layer
```
Next.js Application
├── Layout & Navigation
├── Pages
│   ├── Dashboard
│   ├── Profile Management
│   ├── Content Editor
│   ├── Analytics
│   └── Scheduler
├── Components
│   ├── UI Components
│   ├── Forms
│   ├── Charts
│   └── Modals
├── State Management (Zustand)
├── API Client (Axios)
└── Authentication (JWT)
```

### Backend Layer
```
FastAPI Application
├── API Routes
│   ├── /api/auth
│   ├── /api/profile
│   ├── /api/content
│   ├── /api/comments
│   ├── /api/messages
│   ├── /api/analytics
│   └── /api/scheduler
├── Services (Business Logic)
│   ├── AuthService
│   ├── ProfileService
│   ├── ContentService
│   ├── CommentService
│   ├── MessageService
│   ├── AnalyticsService
│   └── SchedulerService
├── LangGraph Agents
│   ├── ContentAgent
│   ├── CommentAgent
│   └── MessageAgent
├── Models
│   ├── Database Models (SQLAlchemy)
│   └── Pydantic Schemas
├── Core
│   ├── Configuration
│   ├── Database Connection
│   └── Security (JWT, OAuth)
└── Utils
    └── Logging
```

## Data Flow

### Content Generation Flow
```
User Request
    │
    ▼
Route Handler (/api/content/generate)
    │
    ▼
ContentService.generate_content()
    │
    ├─► Fetch User Profile
    │   └─► Database
    │
    ├─► Fetch User Memory/Preferences
    │   └─► Qdrant (Vector DB)
    │
    ├─► Create RAG Context
    │   ├─► Resume from storage
    │   ├─► GitHub data
    │   └─► Past posts
    │
    ├─► Call LangGraph ContentAgent
    │   ├─► LLM (OpenAI GPT-4)
    │   ├─► Generate content
    │   ├─► Add hashtags
    │   ├─► Optimize SEO
    │   └─► Generate hooks/CTAs
    │
    ├─► Store in Database
    │   └─► Posts table
    │
    └─► Cache in Redis
        └─► User's recent posts

Response: Generated content with metadata
```

### LinkedIn OAuth Flow
```
User clicks "Connect LinkedIn"
    │
    ▼
Frontend redirects to LinkedIn OAuth
    │
    ▼
User authorizes LinkedMind AI
    │
    ▼
LinkedIn redirects to /api/auth/callback
    │
    ▼
AuthService.handle_linkedin_callback()
    │
    ├─► Exchange code for access token
    │
    ├─► Fetch LinkedIn profile data
    │   └─► LinkedIn API
    │
    ├─► Create/update user in database
    │
    ├─► Store encrypted tokens
    │   └─► PostgreSQL
    │
    ├─► Generate JWT token
    │
    └─► Return token to frontend

Frontend stores token in localStorage
User authenticated and redirected to dashboard
```

### Scheduling & Publishing Flow
```
User schedules posts
    │
    ▼
POST /api/scheduler/queue
    │
    ▼
SchedulerService.queue_posts()
    │
    ├─► Update post status to "scheduled"
    │
    ├─► Store scheduled_at timestamp
    │   └─► PostgreSQL
    │
    └─► Queue job in Redis
        └─► Background worker

Background Worker (Celery/APScheduler)
    │
    ├─► Check Redis queue
    │
    ├─► When scheduled_at reached:
    │   │
    │   ├─► Fetch post from database
    │   │
    │   ├─► Call LinkedIn API to publish
    │   │
    │   ├─► Update post status to "published"
    │   │
    │   ├─► Store linkedin_post_id
    │   │
    │   └─► Update published_at timestamp
    │
    └─► Log analytics event
```

## Database Schema

### Users Table
```sql
users
├── id (PK)
├── email (UNIQUE)
├── linkedin_id (UNIQUE)
├── linkedin_access_token (Encrypted)
├── linkedin_refresh_token (Encrypted)
├── first_name
├── last_name
├── profile_picture_url
├── created_at
├── updated_at
└── last_login
```

### Profiles Table
```sql
profiles
├── id (PK)
├── user_id (FK)
├── headline
├── about
├── profile_url
├── industry
├── location
├── followers_count
├── connections_count
├── writing_style (JSON)
├── professional_tone
├── interests (JSON)
├── goals (JSON)
├── embeddings_metadata (JSON)
├── created_at
├── updated_at
└── analyzed_at
```

### Posts Table
```sql
posts
├── id (PK)
├── user_id (FK)
├── content
├── content_type
├── hashtags (JSON)
├── mentions (JSON)
├── media_urls (JSON)
├── status
├── linkedin_post_id
├── generated_by_agent
├── generation_prompt
├── scheduled_at
├── published_at
├── impressions
├── likes
├── comments_count
├── shares
├── created_at
└── updated_at
```

## API Layers

### Request Flow
```
Client Request
    │
    ▼
CORS Middleware
    │
    ▼
Trusted Host Middleware
    │
    ▼
Rate Limiter
    │
    ▼
Authentication (JWT)
    │
    ▼
Route Handler
    │
    ▼
Dependency Injection
    │
    ▼
Service Layer (Business Logic)
    │
    ├─► Database Operations
    ├─► LLM Calls
    ├─► External APIs (LinkedIn)
    └─► Cache Operations
    │
    ▼
Response Serialization
    │
    ▼
Response Headers (CORS, Cache)
    │
    ▼
Client Response
```

## Security Layers

```
1. HTTPS/TLS Encryption
   └─► All data in transit encrypted

2. JWT Authentication
   ├─► Short-lived access tokens
   ├─► Refresh token rotation
   └─► Token blacklisting

3. OAuth 2.0
   ├─► Secure LinkedIn integration
   ├─► Token encryption in database
   └─► Automatic token refresh

4. Database Security
   ├─► SQL injection prevention (ORM)
   ├─► Connection pooling
   ├─► Row-level security
   └─► Encrypted sensitive fields

5. API Security
   ├─► Rate limiting
   ├─► Input validation
   ├─► CORS protection
   └─► CSRF tokens

6. Audit Logging
   ├─► All user actions logged
   ├─► Sensitive operations tracked
   └─► Error reporting
```

## Scalability Considerations

### Horizontal Scaling
- Stateless backend servers (multiple FastAPI instances)
- Load balancing with Nginx
- Database connection pooling

### Vertical Scaling
- CDN for static assets (Cloudflare)
- Redis cache layer for hot data
- Database indexing and optimization

### Async Operations
- Background jobs with Celery/APScheduler
- Queue management with Redis
- Long-running operations (post publishing, analytics sync)

## Deployment Architecture

### Production Environment
```
User
  │
  ▼
Cloudflare (CDN)
  │
  ▼
Nginx (Reverse Proxy, Load Balancer)
  ├─► Frontend (Vercel/Render)
  ├─► Backend API (Railway/Render)
  ├─► Database (Supabase PostgreSQL)
  ├─► Cache (Redis Cloud)
  └─► Vector DB (Qdrant Cloud)
```

### Container Orchestration (Optional)
- Kubernetes for large-scale deployments
- Docker containers for all services
- Helm charts for configuration management

## Technology Decisions

### Why FastAPI?
- Fast performance (ASGI)
- Easy async support
- Built-in API documentation (OpenAPI/Swagger)
- Type safety with Python type hints
- Great for microservices

### Why Next.js?
- SSR/SSG for better SEO
- File-based routing
- API routes
- Built-in optimization
- Great developer experience

### Why PostgreSQL?
- ACID compliance
- JSON support
- Strong consistency
- Great for relational data
- Production-ready

### Why Qdrant?
- Specialized for vector search
- Easy to integrate
- Scalable
- Good for semantic search and RAG

### Why LangGraph?
- Built for agent workflows
- State management
- Message passing
- Streaming support
- Great for LLM applications
