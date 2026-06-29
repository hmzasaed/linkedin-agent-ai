# Deployment Guide

## Table of Contents
1. [Prerequisites](#prerequisites)
2. [Local Development](#local-development)
3. [Docker Deployment](#docker-deployment)
4. [Railway Deployment](#railway-deployment)
5. [Render Deployment](#render-deployment)
6. [Vercel Deployment (Frontend)](#vercel-deployment-frontend)
7. [AWS Deployment](#aws-deployment)
8. [Monitoring & Logs](#monitoring--logs)
9. [Troubleshooting](#troubleshooting)

## Prerequisites

- Docker & Docker Compose (for containerized deployment)
- Git
- Python 3.11+ (for local development)
- Node.js 18+ (for frontend development)
- PostgreSQL 15+ (if not using cloud database)
- Redis 7+ (if not using cloud cache)
- Qdrant (for embeddings)
- OpenAI API key
- LinkedIn OAuth credentials
- GitHub account (for CI/CD)

## Local Development

### 1. Setup Environment

```bash
# Clone repository
git clone https://github.com/yourusername/linkedin-agent.git
cd linkedin-agent

# Copy environment file
cp backend/.env.example backend/.env

# Edit backend/.env with your credentials
# LINKEDIN_CLIENT_ID=your-client-id
# LINKEDIN_CLIENT_SECRET=your-client-secret
# OPENAI_API_KEY=your-openai-key
# JWT_SECRET_KEY=your-secret-key-min-32-chars
```

### 2. Start Services with Docker Compose

```bash
# Build images
docker-compose build

# Start all services
docker-compose up -d

# Check status
docker-compose ps

# View logs
docker-compose logs -f backend
docker-compose logs -f frontend
```

### 3. Initialize Database

```bash
# Run migrations
docker-compose exec backend alembic upgrade head

# Seed initial data (optional)
docker-compose exec backend python -m app.cli seed
```

### 4. Access Applications

- Frontend: http://localhost:3000
- Backend API: http://localhost:8000
- API Documentation: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc
- pgAdmin (Database): http://localhost:5050
- Qdrant Dashboard: http://localhost:6333/dashboard

## Docker Deployment

### Building Docker Images

```bash
# Build backend
docker build -f backend/Dockerfile -t linkedmind-backend:1.0.0 .

# Build frontend
docker build -f frontend/Dockerfile -t linkedmind-frontend:1.0.0 .

# Tag for registry
docker tag linkedmind-backend:1.0.0 your-registry/linkedmind-backend:1.0.0
docker tag linkedmind-frontend:1.0.0 your-registry/linkedmind-frontend:1.0.0

# Push to registry
docker push your-registry/linkedmind-backend:1.0.0
docker push your-registry/linkedmind-frontend:1.0.0
```

### Production Docker Compose

Create `docker-compose.prod.yml`:

```yaml
version: '3.8'

services:
  postgres:
    image: postgres:15-alpine
    environment:
      POSTGRES_USER: ${DB_USER}
      POSTGRES_PASSWORD: ${DB_PASSWORD}
      POSTGRES_DB: ${DB_NAME}
    volumes:
      - postgres_data:/var/lib/postgresql/data
    restart: unless-stopped

  redis:
    image: redis:7-alpine
    volumes:
      - redis_data:/data
    restart: unless-stopped

  qdrant:
    image: qdrant/qdrant:latest
    environment:
      QDRANT_API_KEY: ${QDRANT_API_KEY}
    volumes:
      - qdrant_data:/qdrant/storage
    restart: unless-stopped

  backend:
    image: your-registry/linkedmind-backend:1.0.0
    environment:
      DATABASE_URL: postgresql://${DB_USER}:${DB_PASSWORD}@postgres:5432/${DB_NAME}
      REDIS_URL: redis://redis:6379/0
      SECRET_KEY: ${SECRET_KEY}
      DEBUG: "false"
      ENVIRONMENT: production
    depends_on:
      - postgres
      - redis
      - qdrant
    restart: unless-stopped
    ports:
      - "8000:8000"

  frontend:
    image: your-registry/linkedmind-frontend:1.0.0
    environment:
      NEXT_PUBLIC_API_URL: ${API_URL}
    restart: unless-stopped
    ports:
      - "3000:3000"

  nginx:
    image: nginx:alpine
    ports:
      - "80:80"
      - "443:443"
    volumes:
      - ./infra/nginx.conf:/etc/nginx/nginx.conf:ro
      - ./infra/ssl:/etc/nginx/ssl:ro
    depends_on:
      - backend
      - frontend
    restart: unless-stopped

volumes:
  postgres_data:
  redis_data:
  qdrant_data:
```

## Railway Deployment

### 1. Create Railway Account
- Go to https://railway.app
- Sign up with GitHub

### 2. Create New Project
```bash
# Install Railway CLI
npm i -g @railway/cli

# Login
railway login

# Create project
railway init

# Link your repository
railway link
```

### 3. Configure Services

**Railway.json:**
```json
{
  "services": {
    "backend": {
      "build": {
        "context": ".",
        "dockerfile": "backend/Dockerfile"
      },
      "start": "uvicorn app.main:app --host 0.0.0.0 --port $PORT",
      "env": {
        "PORT": "8000"
      }
    },
    "frontend": {
      "build": {
        "context": ".",
        "dockerfile": "frontend/Dockerfile"
      },
      "start": "npm start",
      "env": {
        "PORT": "3000"
      }
    }
  }
}
```

### 4. Add Environment Variables
```bash
railway variables add LINKEDIN_CLIENT_ID=xxx
railway variables add LINKEDIN_CLIENT_SECRET=xxx
railway variables add OPENAI_API_KEY=xxx
railway variables add SECRET_KEY=xxx
railway variables add DATABASE_URL=postgresql://...
railway variables add REDIS_URL=redis://...
```

### 5. Deploy
```bash
# Deploy
railway up

# View logs
railway logs

# Monitor
railway monitor
```

## Render Deployment

### 1. Create Render Account
- Go to https://render.com
- Sign up with GitHub

### 2. Create Web Services

**Backend Service:**
1. New → Web Service
2. Connect GitHub repository
3. Name: linkedmind-backend
4. Environment: Python 3
5. Build Command: `pip install -r backend/requirements.txt`
6. Start Command: `uvicorn app.main:app --host 0.0.0.0 --port 8000`
7. Add environment variables
8. Deploy

**Frontend Service:**
1. New → Static Site
2. Connect GitHub repository
3. Name: linkedmind-frontend
4. Build Command: `cd frontend && npm install && npm run build`
5. Publish Directory: `frontend/.next`
6. Deploy

### 3. Connect Database

1. New → PostgreSQL
2. Name: linkedmind-db
3. Copy connection string to backend environment

### 4. Connect Cache

1. New → Redis
2. Name: linkedmind-redis
3. Copy connection string to backend environment

### 5. Environment Variables

Backend service environment:
```
DATABASE_URL=<from PostgreSQL>
REDIS_URL=<from Redis>
LINKEDIN_CLIENT_ID=xxx
LINKEDIN_CLIENT_SECRET=xxx
OPENAI_API_KEY=xxx
SECRET_KEY=xxx
```

## Vercel Deployment (Frontend)

### 1. Deploy to Vercel

```bash
# Install Vercel CLI
npm i -g vercel

# Login
vercel login

# Deploy
cd frontend
vercel
```

### 2. Configuration

**vercel.json:**
```json
{
  "buildCommand": "npm run build",
  "outputDirectory": ".next",
  "framework": "nextjs",
  "env": {
    "NEXT_PUBLIC_API_URL": "@api_url"
  }
}
```

### 3. Environment Variables

Set in Vercel dashboard:
```
NEXT_PUBLIC_API_URL=https://api.example.com
```

## AWS Deployment

### Option 1: ECS + RDS + ElastiCache

```bash
# Install AWS CLI
aws configure

# Create ECR repositories
aws ecr create-repository --repository-name linkedmind-backend
aws ecr create-repository --repository-name linkedmind-frontend

# Build and push images
aws ecr get-login-password --region us-east-1 | docker login --username AWS --password-stdin <account-id>.dkr.ecr.us-east-1.amazonaws.com

docker tag linkedmind-backend:1.0.0 <account-id>.dkr.ecr.us-east-1.amazonaws.com/linkedmind-backend:1.0.0
docker push <account-id>.dkr.ecr.us-east-1.amazonaws.com/linkedmind-backend:1.0.0

# Create RDS instance
aws rds create-db-instance \
  --db-instance-identifier linkedmind-db \
  --db-instance-class db.t3.micro \
  --engine postgres \
  --allocated-storage 20

# Create ElastiCache cluster
aws elasticache create-cache-cluster \
  --cache-cluster-id linkedmind-redis \
  --cache-node-type cache.t3.micro \
  --engine redis

# Create ALB
aws elbv2 create-load-balancer \
  --name linkedmind-lb \
  --subnets subnet-xxx subnet-yyy \
  --type application

# Create ECS cluster
aws ecs create-cluster --cluster-name linkedmind

# Register task definitions
aws ecs register-task-definition --cli-input-json file://backend-task-def.json
aws ecs register-task-definition --cli-input-json file://frontend-task-def.json

# Create services
aws ecs create-service --cluster linkedmind --service-name backend --task-definition linkedmind-backend
aws ecs create-service --cluster linkedmind --service-name frontend --task-definition linkedmind-frontend
```

### Option 2: Elastic Beanstalk

```bash
# Install EB CLI
pip install awsebcli

# Initialize
eb init -p docker linkedmind-app

# Create environment
eb create linkedmind-prod

# Deploy
eb deploy

# Monitor
eb logs
eb health
```

## Monitoring & Logs

### Application Logs
```bash
# View logs
docker-compose logs -f backend
docker-compose logs -f frontend

# Log file location
/var/log/linkedmind/app.log

# Docker logs
docker logs linkedmind-backend
```

### Database Monitoring
```bash
# Connect to PostgreSQL
psql postgresql://user:password@localhost/linkedmind

# Check database size
SELECT pg_size_pretty(pg_database_size('linkedmind'));

# Check slow queries
SELECT * FROM pg_stat_statements ORDER BY mean_time DESC;
```

### Performance Monitoring
- New Relic
- DataDog
- Prometheus
- Grafana

### Health Checks
```bash
# Backend health
curl http://localhost:8000/health

# Frontend health
curl http://localhost:3000

# Database
docker-compose exec postgres pg_isready
```

## Troubleshooting

### Backend Issues

**Port Already in Use:**
```bash
# Find process using port 8000
lsof -i :8000

# Kill process
kill -9 <PID>
```

**Database Connection Error:**
```bash
# Check database is running
docker-compose ps postgres

# Check credentials
docker-compose logs postgres

# Reset database
docker-compose down -v
docker-compose up postgres
```

**Out of Memory:**
```bash
# Check memory usage
docker stats

# Increase Docker memory limits
# In Docker Desktop: Preferences → Resources
```

### Frontend Issues

**Build Fails:**
```bash
# Clear cache
rm -rf frontend/.next
npm run clean

# Rebuild
npm run build
```

**Port Conflict:**
```bash
# Change port in next.config.js
# Or kill process using port 3000
```

### Deployment Issues

**GitHub Actions Failure:**
```bash
# Check action logs on GitHub
# Verify environment variables in Actions secrets
# Check Docker Hub credentials
```

**SSL Certificate Issues:**
```bash
# Generate new certificate
openssl req -x509 -nodes -days 365 -newkey rsa:2048 -keyout /path/to/key.key -out /path/to/cert.crt

# Update Nginx config
# Restart Nginx
nginx -s reload
```

## Health Check & Monitoring Script

```bash
#!/bin/bash

# linkedmind-health-check.sh

echo "Checking LinkedMind AI Services..."

# Backend
echo -n "Backend API: "
curl -s http://localhost:8000/health | jq '.status' || echo "DOWN"

# Frontend
echo -n "Frontend: "
curl -s http://localhost:3000 | head -1 | grep -q "<!DOCTYPE" && echo "UP" || echo "DOWN"

# Database
echo -n "Database: "
docker-compose exec -T postgres pg_isready > /dev/null && echo "UP" || echo "DOWN"

# Redis
echo -n "Redis: "
docker-compose exec -T redis redis-cli ping > /dev/null && echo "UP" || echo "DOWN"

# Qdrant
echo -n "Qdrant: "
curl -s http://localhost:6333/health | jq '.title' > /dev/null && echo "UP" || echo "DOWN"

echo "✓ Health check complete"
```

## Production Checklist

- [ ] Environment variables configured
- [ ] SSL/TLS certificates installed
- [ ] Database backups configured
- [ ] Logging and monitoring setup
- [ ] CI/CD pipelines tested
- [ ] Error tracking configured
- [ ] Performance monitoring active
- [ ] Rate limiting configured
- [ ] Security headers enabled
- [ ] CORS properly configured
- [ ] Database indexes optimized
- [ ] Cache strategy defined
- [ ] Disaster recovery plan created
