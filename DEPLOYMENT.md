# 🚀 Deployment Guide

## Overview

This guide covers deploying the Sales Analyzer SaaS application to production.

## Deployment Options

### 1. Traditional VPS (DigitalOcean, AWS EC2, etc.)
### 2. Docker + Docker Compose
### 3. Platform as a Service (Heroku, Render, Railway)
### 4. Separate deployments (Vercel for frontend, AWS Lambda for backend)

---

## Option 1: Docker Deployment (Recommended)

### 1.1 Create Dockerfiles

**Backend Dockerfile** (`backend/Dockerfile`):
```dockerfile
FROM python:3.11-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY app ./app
COPY run.py .

EXPOSE 8000

CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
```

**Frontend Dockerfile** (`frontend/Dockerfile`):
```dockerfile
FROM node:18-alpine as build

WORKDIR /app

COPY package*.json ./
RUN npm ci

COPY . .
RUN npm run build

FROM nginx:alpine
COPY --from=build /app/dist /usr/share/nginx/html
COPY nginx.conf /etc/nginx/conf.d/default.conf
EXPOSE 80

CMD ["nginx", "-g", "daemon off;"]
```

**Frontend nginx.conf**:
```nginx
server {
    listen 80;
    server_name _;
    root /usr/share/nginx/html;
    index index.html;

    location / {
        try_files $uri $uri/ /index.html;
    }

    location /api {
        proxy_pass http://backend:8000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
    }
}
```

### 1.2 Docker Compose

**docker-compose.yml** (root directory):
```yaml
version: '3.8'

services:
  backend:
    build: ./backend
    container_name: sales-analyzer-backend
    ports:
      - "8000:8000"
    environment:
      - ENVIRONMENT=production
    restart: unless-stopped

  frontend:
    build: ./frontend
    container_name: sales-analyzer-frontend
    ports:
      - "80:80"
    depends_on:
      - backend
    restart: unless-stopped
```

### 1.3 Deploy

```bash
# Build and start
docker-compose up -d

# View logs
docker-compose logs -f

# Stop
docker-compose down
```

---

## Option 2: VPS Deployment (Ubuntu/Debian)

### 2.1 Server Setup

```bash
# Update system
sudo apt update && sudo apt upgrade -y

# Install Python
sudo apt install python3 python3-pip python3-venv -y

# Install Node.js
curl -fsSL https://deb.nodesource.com/setup_18.x | sudo -E bash -
sudo apt install nodejs -y

# Install nginx
sudo apt install nginx -y
```

### 2.2 Backend Deployment

```bash
# Clone repository
git clone <your-repo-url>
cd supermarket-sales-analysis/backend

# Create virtual environment
python3 -m venv venv
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Install supervisor for process management
sudo apt install supervisor -y

# Create supervisor config
sudo nano /etc/supervisor/conf.d/sales-analyzer.conf
```

**Supervisor config**:
```ini
[program:sales-analyzer-backend]
directory=/path/to/supermarket-sales-analysis/backend
command=/path/to/venv/bin/uvicorn app.main:app --host 0.0.0.0 --port 8000
autostart=true
autorestart=true
stderr_logfile=/var/log/sales-analyzer-backend.err.log
stdout_logfile=/var/log/sales-analyzer-backend.out.log
user=www-data
```

```bash
# Start supervisor
sudo supervisorctl reread
sudo supervisorctl update
sudo supervisorctl start sales-analyzer-backend
```

### 2.3 Frontend Deployment

```bash
cd ../frontend

# Install dependencies
npm install

# Build for production
npm run build

# Copy to nginx directory
sudo cp -r dist/* /var/www/html/sales-analyzer/
```

### 2.4 Nginx Configuration

```bash
sudo nano /etc/nginx/sites-available/sales-analyzer
```

**Nginx config**:
```nginx
server {
    listen 80;
    server_name yourdomain.com;

    # Frontend
    location / {
        root /var/www/html/sales-analyzer;
        try_files $uri $uri/ /index.html;
    }

    # Backend API
    location /api {
        proxy_pass http://localhost:8000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
    }
}
```

```bash
# Enable site
sudo ln -s /etc/nginx/sites-available/sales-analyzer /etc/nginx/sites-enabled/

# Test config
sudo nginx -t

# Restart nginx
sudo systemctl restart nginx
```

### 2.5 SSL with Let's Encrypt

```bash
# Install certbot
sudo apt install certbot python3-certbot-nginx -y

# Get certificate
sudo certbot --nginx -d yourdomain.com

# Auto-renewal is set up automatically
```

---

## Option 3: Vercel (Frontend) + Render (Backend)

### 3.1 Deploy Backend to Render

1. Go to [render.com](https://render.com)
2. Create new Web Service
3. Connect your GitHub repository
4. Settings:
   - **Build Command**: `pip install -r requirements.txt`
   - **Start Command**: `uvicorn app.main:app --host 0.0.0.0 --port $PORT`
   - **Root Directory**: `backend`

### 3.2 Deploy Frontend to Vercel

```bash
cd frontend

# Install Vercel CLI
npm i -g vercel

# Deploy
vercel

# Follow prompts
```

Update `frontend/src/services/api.js`:
```javascript
const API_BASE_URL = import.meta.env.PROD 
  ? 'https://your-backend.onrender.com' 
  : 'http://localhost:8000'
```

---

## Option 4: AWS Deployment

### 4.1 Backend on AWS Lambda

Use AWS SAM or Serverless Framework:

```yaml
# serverless.yml
service: sales-analyzer-api

provider:
  name: aws
  runtime: python3.11
  stage: prod
  region: us-east-1

functions:
  api:
    handler: app.main.handler
    events:
      - http:
          path: /{proxy+}
          method: ANY
```

### 4.2 Frontend on S3 + CloudFront

```bash
# Build
npm run build

# Upload to S3
aws s3 sync dist/ s3://your-bucket-name

# Create CloudFront distribution
aws cloudfront create-distribution --origin-domain-name your-bucket-name.s3.amazonaws.com
```

---

## Environment Variables

### Backend (.env)
```
ENVIRONMENT=production
PORT=8000
ALLOWED_ORIGINS=https://yourdomain.com
MAX_FILE_SIZE=10485760
```

### Frontend (.env.production)
```
VITE_API_BASE_URL=https://api.yourdomain.com
```

---

## Security Checklist

- [ ] Change CORS settings for production domains
- [ ] Enable HTTPS/SSL
- [ ] Set up rate limiting
- [ ] Add file size limits
- [ ] Enable security headers
- [ ] Set up monitoring and alerts
- [ ] Configure firewall rules
- [ ] Regular security updates
- [ ] Backup strategy

---

## Monitoring

### Tools to Consider
- **Sentry**: Error tracking
- **New Relic**: Performance monitoring
- **DataDog**: Infrastructure monitoring
- **CloudWatch**: AWS monitoring

### Health Checks
```bash
# Backend health
curl https://api.yourdomain.com/health

# Frontend health
curl https://yourdomain.com
```

---

## CI/CD Pipeline

### GitHub Actions Example

`.github/workflows/deploy.yml`:
```yaml
name: Deploy

on:
  push:
    branches: [main]

jobs:
  deploy-backend:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v2
      - name: Deploy to server
        run: |
          # Your deployment script

  deploy-frontend:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v2
      - name: Build and deploy
        run: |
          cd frontend
          npm ci
          npm run build
          # Deploy to S3 or Vercel
```

---

## Backup & Disaster Recovery

Since data is not persisted in MVP:
- Backup application code regularly
- Version control with Git
- Document configuration
- Keep deployment scripts updated

---

## Scaling Considerations

### Horizontal Scaling
- Load balancer (nginx, AWS ALB)
- Multiple backend instances
- CDN for frontend assets

### Performance Optimization
- Response caching
- Database for large datasets
- Background job processing
- File upload to S3

---

## Cost Estimation

### Small Scale (< 1000 users)
- **VPS**: $5-20/month
- **Vercel + Render**: $0-10/month
- **AWS**: $10-30/month

### Medium Scale (1000-10000 users)
- **VPS**: $40-100/month
- **Cloud**: $50-200/month

---

## Rollback Strategy

```bash
# Docker rollback
docker-compose down
docker-compose up -d --build

# Git rollback
git revert HEAD
git push
```

---

## Support & Maintenance

- Monitor error logs daily
- Update dependencies monthly
- Security patches immediately
- Performance reviews quarterly
