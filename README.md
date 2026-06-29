<<<<<<< HEAD
# LinkedMind AI - Production-Ready LinkedIn Agentic AI Platform

## 🚀 Overview

LinkedMind AI is a comprehensive, production-ready platform that acts as your personal LinkedIn manager. It uses advanced AI agents (LangGraph, LangChain, OpenAI) to understand your LinkedIn profile, writing style, and engagement patterns to generate personalized content, comments, and messages.

### Key Features

- **LinkedIn Authentication**: Secure OAuth integration for LinkedIn
- **Profile Analysis**: Deep analysis of your LinkedIn profile, headline, about, experience, skills, recommendations
- **Content Generation**: AI-powered generation of posts, articles, carousels, polls with hashtags and CTAs
- **Intelligent Commenting**: Context-aware comments (technical, professional, funny, motivational, educational)
- **Personalized Messaging**: Smart connection requests, cold outreach, recruiter messages, investor pitches
- **RAG System**: Retrieval-augmented generation using resume, GitHub, portfolio, website, past posts
- **Memory System**: Remembers writing style, favorite topics, preferred hashtags, best posting times
- **Scheduler**: Queue posts, schedule publishing, retry failed posts
- **Analytics**: Track impressions, likes, engagement rate, followers, best posting hours
- **Vector Embeddings**: Qdrant vector database for semantic search and similarity matching

## 📋 Tech Stack

### Backend
- **Framework**: FastAPI
- **Language**: Python 3.11+
- **AI/LLM**: LangGraph, LangChain, OpenAI GPT-4
- **Database**: PostgreSQL (primary), Redis (cache)
- **Vector DB**: Qdrant (embeddings)
- **Authentication**: JWT, OAuth 2.0
- **Testing**: pytest

### Frontend
- **Framework**: Next.js 14
- **UI Library**: React 18, Tailwind CSS
- **State Management**: Zustand
- **HTTP Client**: Axios
- **Testing**: Jest, React Testing Library

### Infrastructure
- **Containerization**: Docker, Docker Compose
- **CI/CD**: GitHub Actions
- **Deployment**: Railway, Render, Vercel, Supabase, Qdrant Cloud
- **Reverse Proxy**: Nginx
- **CDN**: Cloudflare

## 🏗️ Project Structure

```
linkedin-agent/
├── backend/                    # FastAPI backend
│   ├── app/
│   │   ├── api/               # API routes
│   │   │   ├── routes/        # Route handlers
│   │   │   │   ├── auth.py
│   │   │   │   ├── profile.py
│   │   │   │   ├── content.py
│   │   │   │   ├── comments.py
│   │   │   │   ├── messages.py
│   │   │   │   ├── analytics.py
│   │   │   │   └── scheduler.py
│   │   ├── agents/            # LangGraph agents
│   │   │   ├── content_agent.py
│   │   │   ├── comment_agent.py
│   │   │   └── message_agent.py
│   │   ├── services/          # Business logic
│   │   │   ├── auth_service.py
│   │   │   ├── profile_service.py
│   │   │   ├── content_service.py
│   │   │   ├── comment_service.py
│   │   │   ├── message_service.py
│   │   │   ├── analytics_service.py
│   │   │   └── scheduler_service.py
│   │   ├── models/            # Database models & schemas
│   │   │   ├── database.py    # SQLAlchemy ORM models
│   │   │   └── schemas.py     # Pydantic schemas
│   │   ├── core/              # Core configuration
│   │   │   ├── config.py
│   │   │   ├── database.py
│   │   │   └── security.py
│   │   ├── utils/             # Utilities
│   │   │   └── logging.py
│   │   └── main.py            # Application entry point
│   ├── tests/                 # Tests
│   ├── requirements.txt       # Python dependencies
│   ├── Dockerfile
│   └── .env.example
│
├── frontend/                  # Next.js frontend
│   ├── src/
│   │   ├── app/              # Next.js pages & layouts
│   │   ├── components/       # React components
│   │   ├── hooks/            # Custom hooks
│   │   ├── lib/              # Utilities & API client
│   │   ├── store/            # Zustand store
│   │   └── types/            # TypeScript types
│   ├── public/               # Static files
│   ├── package.json
│   ├── tsconfig.json
│   ├── next.config.js
│   ├── tailwind.config.ts
│   ├── Dockerfile
│   └── .dockerignore
│
├── database/                 # Database
│   ├── migrations/          # Alembic migrations
│   │   └── 001_initial_schema.py
│   └── schema.sql
│
├── docs/                    # Documentation
│   ├── API_DOCUMENTATION.md
│   ├── DEPLOYMENT_GUIDE.md
│   ├── ARCHITECTURE.md
│   └── ER_DIAGRAM.md
│
├── infra/                   # Infrastructure
│   ├── docker-compose.yml
│   ├── nginx.conf
│   └── ssl/
│
├── .github/
│   └── workflows/           # CI/CD pipelines
│       ├── backend.yml
│       ├── frontend.yml
│       └── database.yml
│
└── README.md
```

## 🚀 Quick Start

### Prerequisites
- Docker & Docker Compose
- Python 3.11+
- Node.js 18+
- PostgreSQL 15+
- Redis 7+
- Qdrant

### Development Setup

1. **Clone the repository**
```bash
git clone https://github.com/yourusername/linkedin-agent.git
cd linkedin-agent
```

2. **Environment Setup**
```bash
# Copy environment file
cp backend/.env.example backend/.env

# Edit .env with your credentials
# LINKEDIN_CLIENT_ID=your-client-id
# LINKEDIN_CLIENT_SECRET=your-client-secret
# OPENAI_API_KEY=your-openai-key
```

3. **Start with Docker Compose**
```bash
docker-compose up -d
```

4. **Initialize Database**
```bash
docker-compose exec backend alembic upgrade head
```

5. **Access Applications**
- Frontend: http://localhost:3000
- Backend API: http://localhost:8000
- API Docs: http://localhost:8000/docs

### Local Development

**Backend:**
```bash
cd backend
python -m venv venv
source venv/bin/activate  # or `venv\\Scripts\\activate` on Windows
pip install -r requirements.txt
export FLASK_ENV=development
uvicorn app.main:app --reload
```

**Frontend:**
```bash
cd frontend
npm install
npm run dev
```

## 📚 API Endpoints

### Authentication
- `POST /api/auth/login` - Login with email/password
- `GET /api/auth/linkedin-auth-url` - Get LinkedIn OAuth URL
- `GET /api/auth/callback` - Handle LinkedIn callback
- `GET /api/auth/me` - Get current user
- `POST /api/auth/refresh-token` - Refresh JWT token

### Profile
- `GET /api/profile/me` - Get user's LinkedIn profile
- `POST /api/profile/analyze` - Analyze profile and extract insights
- `POST /api/profile/sync` - Sync profile with LinkedIn
- `GET /api/profile/insights` - Get profile insights

### Content
- `POST /api/content/generate` - Generate content
- `GET /api/content/feed` - Get generated posts
- `POST /api/content/schedule` - Schedule post
- `POST /api/content/publish` - Publish post immediately
- `DELETE /api/content/{post_id}` - Delete draft post

### Comments
- `POST /api/comments/generate` - Generate comment
- `GET /api/comments/history` - Get comment history
- `POST /api/comments/{comment_id}/post` - Post comment
- `DELETE /api/comments/{comment_id}` - Delete draft comment

### Messages
- `POST /api/messages/generate` - Generate message
- `GET /api/messages/templates` - Get message templates
- `GET /api/messages/history` - Get message history
- `POST /api/messages/{message_id}/send` - Send message
- `DELETE /api/messages/{message_id}` - Delete draft message

### Analytics
- `GET /api/analytics/summary` - Get analytics summary
- `GET /api/analytics/history` - Get analytics history
- `GET /api/analytics/engagement` - Get engagement metrics
- `GET /api/analytics/best-times` - Get best posting times
- `POST /api/analytics/sync` - Sync analytics from LinkedIn

### Scheduler
- `POST /api/scheduler/queue` - Queue posts
- `GET /api/scheduler/schedule` - Get schedule
- `POST /api/scheduler/start` - Start scheduler
- `POST /api/scheduler/stop` - Stop scheduler
- `GET /api/scheduler/upcoming` - Get upcoming posts

## 🔐 Security

- JWT-based authentication
- OAuth 2.0 for LinkedIn
- Encrypted API keys and tokens
- Rate limiting on API endpoints
- CORS protection
- SQL injection prevention with SQLAlchemy ORM
- Password hashing with bcrypt
- Audit logging
- HTTPS/TLS encryption (production)

## 📊 Database Schema

See [ER_DIAGRAM.md](docs/ER_DIAGRAM.md) for detailed entity relationship diagram.

**Main Tables:**
- `users` - User accounts
- `profiles` - LinkedIn profile data
- `experiences` - Work experience
- `educations` - Education history
- `skills` - User skills
- `recommendations` - LinkedIn recommendations
- `posts` - Generated/scheduled posts
- `comments` - Generated comments
- `messages` - Generated messages
- `analytics` - Daily metrics and analytics
- `memory` - User preferences and behavior patterns

## 🧪 Testing

### Backend
```bash
cd backend
pytest tests/ -v --cov=app
```

### Frontend
```bash
cd frontend
npm run test:coverage
```

## 🐳 Docker Deployment

### Build and Push
```bash
docker-compose build
docker tag linkedmind-backend:latest your-registry/linkedmind-backend:latest
docker tag linkedmind-frontend:latest your-registry/linkedmind-frontend:latest
docker push your-registry/linkedmind-backend:latest
docker push your-registry/linkedmind-frontend:latest
```

### Production Deployment
```bash
docker-compose -f docker-compose.yml up -d
```

## 🌐 Deployment Platforms

### Railway
[Railway Deployment Guide](docs/DEPLOYMENT_GUIDE.md#railway)

### Render
[Render Deployment Guide](docs/DEPLOYMENT_GUIDE.md#render)

### Vercel (Frontend only)
[Vercel Deployment Guide](docs/DEPLOYMENT_GUIDE.md#vercel)

### AWS
[AWS Deployment Guide](docs/DEPLOYMENT_GUIDE.md#aws)

## 📈 Monitoring & Logging

- Application logging to `logs/app.log`
- Log rotation (10MB per file, 10 backups)
- Health checks on all services
- Prometheus metrics (optional)
- Error tracking and reporting

## 🔄 CI/CD Pipeline

GitHub Actions workflows:
- `backend.yml` - Python testing, linting, Docker build & push
- `frontend.yml` - Node testing, Next.js build & Docker push
- `database.yml` - Migration validation

See `.github/workflows/` for configuration.

## 📝 Documentation

- [API Documentation](docs/API_DOCUMENTATION.md)
- [Deployment Guide](docs/DEPLOYMENT_GUIDE.md)
- [Architecture Overview](docs/ARCHITECTURE.md)
- [ER Diagram](docs/ER_DIAGRAM.md)
- [Sequence Diagrams](docs/SEQUENCE_DIAGRAMS.md)

## 🤝 Contributing

1. Create a feature branch
2. Make your changes
3. Run tests and linting
4. Submit a pull request

## 📄 License

MIT License - See LICENSE file

## 🆘 Support

For issues and questions, please create an issue on GitHub.

## 🎯 Future Enhancements

- [ ] Advanced RAG with document processing
- [ ] Real-time LinkedIn feed monitoring
- [ ] Multi-account management
- [ ] A/B testing framework
- [ ] Advanced scheduling with timezone support
- [ ] Team collaboration features
- [ ] API rate limit management
- [ ] Webhook notifications
- [ ] Custom prompt templates
- [ ] Advanced analytics dashboard
- [ ] Bulk operations
- [ ] LinkedIn hashtag trends analysis
=======
# linkedin-agent-ai
>>>>>>> cffb5609f5817292164b2b89f38edafc39081531
