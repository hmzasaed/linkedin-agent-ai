# LinkedMind AI - Quick Reference Guide

## 🚀 Get Started in 5 Minutes

### Prerequisites
- Docker & Docker Compose installed
- Git
- LinkedIn OAuth credentials
- OpenAI API key

### Step 1: Clone & Setup
```bash
git clone https://github.com/yourusername/linkedin-agent.git
cd linkedin-agent
cp backend/.env.example backend/.env
# Edit backend/.env with your credentials
```

### Step 2: Start Services
```bash
docker-compose up -d
docker-compose exec backend alembic upgrade head
```

### Step 3: Access Applications
- **Frontend**: http://localhost:3000
- **Backend API**: http://localhost:8000
- **API Docs**: http://localhost:8000/docs
- **Database**: PostgreSQL on localhost:5432
- **Cache**: Redis on localhost:6379

## 📚 Key Files & Locations

| Component | Location | Purpose |
|-----------|----------|---------|
| Backend Config | `backend/app/core/config.py` | Main configuration |
| Database Models | `backend/app/models/database.py` | ORM models |
| API Routes | `backend/app/api/routes/` | Endpoint handlers |
| Services | `backend/app/services/` | Business logic |
| Agents | `backend/app/agents/` | LangGraph workflows |
| Frontend Components | `frontend/src/components/` | React components |
| API Client | `frontend/src/lib/api.ts` | HTTP client |
| Database Migrations | `database/migrations/` | DB schema updates |
| Docker Compose | `docker-compose.yml` | Local development setup |
| CI/CD Workflows | `.github/workflows/` | GitHub Actions |

## 🔧 Common Commands

### Backend Development
```bash
# Install dependencies
pip install -r backend/requirements.txt

# Run linting
flake8 backend/app
black backend/app
mypy backend/app

# Run tests
pytest backend/tests

# Start development server
uvicorn app.main:app --reload
```

### Frontend Development
```bash
# Install dependencies
cd frontend && npm install

# Run development server
npm run dev

# Build for production
npm run build

# Run tests
npm run test

# Type checking
npm run type-check
```

### Database
```bash
# Create migration
alembic revision --autogenerate -m "message"

# Apply migrations
alembic upgrade head

# Rollback migration
alembic downgrade -1

# Connect to database
psql postgresql://linkedmind:linkedmind_password@localhost/linkedmind
```

### Docker
```bash
# Build all services
docker-compose build

# Start all services
docker-compose up -d

# View logs
docker-compose logs -f

# Stop all services
docker-compose down

# Remove volumes (clean slate)
docker-compose down -v
```

## 📖 API Endpoints Cheat Sheet

### Authentication
```
POST   /api/auth/login
GET    /api/auth/linkedin-auth-url
GET    /api/auth/callback
GET    /api/auth/me
POST   /api/auth/refresh-token
```

### Profile
```
GET    /api/profile/me
POST   /api/profile/analyze
POST   /api/profile/sync
GET    /api/profile/insights
```

### Content
```
POST   /api/content/generate
GET    /api/content/feed
POST   /api/content/schedule
POST   /api/content/publish
DELETE /api/content/{post_id}
```

### Comments
```
POST   /api/comments/generate
GET    /api/comments/history
POST   /api/comments/{id}/post
DELETE /api/comments/{id}
```

### Messages
```
POST   /api/messages/generate
GET    /api/messages/templates
GET    /api/messages/history
POST   /api/messages/{id}/send
DELETE /api/messages/{id}
```

### Analytics
```
GET    /api/analytics/summary
GET    /api/analytics/history
GET    /api/analytics/engagement
GET    /api/analytics/best-times
POST   /api/analytics/sync
```

### Scheduler
```
POST   /api/scheduler/queue
GET    /api/scheduler/schedule
POST   /api/scheduler/start
POST   /api/scheduler/stop
GET    /api/scheduler/upcoming
```

## 🔐 Environment Variables

### Required
```
LINKEDIN_CLIENT_ID=xxx
LINKEDIN_CLIENT_SECRET=xxx
OPENAI_API_KEY=xxx
SECRET_KEY=your-secret-key-min-32-chars
```

### Optional (defaults provided)
```
DATABASE_URL=postgresql://...
REDIS_URL=redis://...
QDRANT_URL=http://...
DEBUG=false
ENVIRONMENT=production
```

## 🧪 Testing

### Run All Tests
```bash
pytest backend/tests -v
npm run test
```

### Coverage Report
```bash
pytest backend/tests --cov=app --cov-report=html
npm run test:coverage
```

### Specific Test File
```bash
pytest backend/tests/test_auth.py -v
```

## 📦 Dependencies Quick Reference

### Backend (Python)
- **FastAPI** - Web framework
- **SQLAlchemy** - ORM
- **Pydantic** - Data validation
- **LangChain** - LLM framework
- **LangGraph** - Agent workflows
- **Qdrant** - Vector database client
- **Redis** - Cache
- **PostgreSQL** - Database

### Frontend (Node.js)
- **Next.js** - React framework
- **React 18** - UI library
- **Tailwind CSS** - Styling
- **Zustand** - State management
- **Axios** - HTTP client
- **TypeScript** - Type safety

## 🚀 Deployment Commands

### Build Docker Images
```bash
docker build -f backend/Dockerfile -t linkedmind-backend:1.0.0 .
docker build -f frontend/Dockerfile -t linkedmind-frontend:1.0.0 .
```

### Push to Registry
```bash
docker tag linkedmind-backend:1.0.0 your-registry/linkedmind-backend:1.0.0
docker push your-registry/linkedmind-backend:1.0.0

docker tag linkedmind-frontend:1.0.0 your-registry/linkedmind-frontend:1.0.0
docker push your-registry/linkedmind-frontend:1.0.0
```

### Deploy to Production
```bash
# Railway
railway up

# Render
render build && render deploy

# Docker Swarm
docker stack deploy -c docker-compose.yml linkedmind

# Kubernetes
kubectl apply -f k8s/
```

## 🔍 Troubleshooting

### Backend Port in Use
```bash
lsof -i :8000
kill -9 <PID>
```

### Database Connection Error
```bash
docker-compose logs postgres
docker-compose exec postgres pg_isready
```

### Frontend Build Error
```bash
rm -rf frontend/.next
npm run clean
npm run build
```

### Docker Out of Memory
```
Docker Desktop → Preferences → Resources → Increase Memory
```

## 📊 Performance Tips

### Database
- Use indexes on frequently queried columns
- Monitor slow queries: `SELECT * FROM pg_stat_statements ORDER BY mean_time DESC`
- Enable connection pooling: `max_connections = 100`

### Cache
- Cache user profiles in Redis (TTL: 1 hour)
- Cache analytics summaries (TTL: 30 minutes)
- Use Redis for session management

### API
- Enable gzip compression
- Use CDN for static files (Cloudflare)
- Implement request/response caching
- Use pagination for large datasets

### Frontend
- Lazy load components
- Optimize images with Next.js Image component
- Code splitting enabled by default
- Static site generation where possible

## 🔐 Security Checklist

- [ ] Change JWT secret key in production
- [ ] Enable HTTPS/TLS
- [ ] Configure CORS properly
- [ ] Set strong database password
- [ ] Use environment variables for secrets
- [ ] Enable rate limiting
- [ ] Setup SQL injection protection
- [ ] Configure CSRF tokens
- [ ] Enable security headers
- [ ] Regular security audits
- [ ] Keep dependencies updated
- [ ] Enable logging and monitoring

## 📈 Monitoring Stack

### Recommended Tools
- **Logging**: ELK Stack, DataDog, New Relic
- **Metrics**: Prometheus, Grafana
- **Error Tracking**: Sentry
- **Performance**: New Relic APM, DataDog
- **Uptime Monitoring**: Pingdom, UptimeRobot

### Health Check
```bash
curl http://localhost:8000/health
curl http://localhost:3000/
```

## 🤝 Git Workflow

### Feature Branch
```bash
git checkout -b feature/your-feature
git add .
git commit -m "feat: description"
git push origin feature/your-feature
```

### Create Pull Request
Push to GitHub and create PR for code review

### Merge & Deploy
After approval, merge to main branch. CI/CD automatically deploys.

## 📞 Support Resources

- **Documentation**: See `docs/` folder
- **API Reference**: http://localhost:8000/docs (Swagger UI)
- **Issues**: GitHub Issues
- **Discussions**: GitHub Discussions

## 🎯 Next Steps After Cloning

1. **Setup Environment**
   - Copy `.env.example` to `.env`
   - Fill in LinkedIn & OpenAI credentials

2. **Initialize Database**
   - `docker-compose exec backend alembic upgrade head`

3. **Implement Services**
   - Replace TODO comments with actual logic
   - Start with AuthService

4. **Build Frontend Components**
   - Create React components
   - Connect to API client

5. **Testing**
   - Write unit tests
   - Write integration tests
   - Run before deploying

6. **Deploy**
   - Choose deployment platform
   - Configure CI/CD
   - Monitor in production

## 📊 Project Stats

- **Backend**: ~2,500 lines of code
- **Frontend**: ~1,000 lines prepared
- **Documentation**: ~2,000 lines
- **API Endpoints**: 30+
- **Database Models**: 11
- **Services**: 7
- **Agents**: 3
- **Files**: 50+

---

**Ready to build? Start with:** `docker-compose up -d`

**Need help? Check:** [IMPLEMENTATION_SUMMARY.md](IMPLEMENTATION_SUMMARY.md) or [README.md](README.md)
