# Deployment Guide

## Prerequisites

1. Google Gemini API Key - Get from [Google AI Studio](https://makersuite.google.com/app/apikey)
2. SMTP credentials (Gmail recommended with App Password)
3. GitHub account
4. Vercel account (for frontend)
5. Render account (for backend)

## Backend Deployment (Render)

### Option 1: Using Render Dashboard

1. Go to [Render Dashboard](https://dashboard.render.com/)
2. Click "New +" → "Web Service"
3. Connect your GitHub repository
4. Configure:
   - **Name**: sales-insight-backend
   - **Region**: Choose closest to your users
   - **Branch**: main
   - **Root Directory**: backend
   - **Runtime**: Python 3
   - **Build Command**: `pip install -r requirements.txt`
   - **Start Command**: `uvicorn main:app --host 0.0.0.0 --port $PORT`

5. Add Environment Variables:
   ```
   GEMINI_API_KEY=your_actual_key
   SMTP_HOST=smtp.gmail.com
   SMTP_PORT=587
   SMTP_USER=your_email@gmail.com
   SMTP_PASSWORD=your_app_password
   SMTP_FROM=your_email@gmail.com
   API_SECRET_KEY=generate_random_string
   RATE_LIMIT_REQUESTS=10
   RATE_LIMIT_PERIOD=60
   ALLOWED_ORIGINS=https://your-frontend.vercel.app
   MAX_FILE_SIZE_MB=10
   ```

6. Click "Create Web Service"
7. Note your backend URL (e.g., `https://sales-insight-backend.onrender.com`)

### Option 2: Using render.yaml

1. Push `render.yaml` to your repository
2. In Render Dashboard, click "New +" → "Blueprint"
3. Connect repository and deploy
4. Add environment variables in Render dashboard

## Frontend Deployment (Vercel)

### Using Vercel Dashboard

1. Go to [Vercel Dashboard](https://vercel.com/dashboard)
2. Click "Add New..." → "Project"
3. Import your GitHub repository
4. Configure:
   - **Framework Preset**: Vite
   - **Root Directory**: frontend
   - **Build Command**: `npm run build`
   - **Output Directory**: dist

5. Add Environment Variable:
   ```
   VITE_API_URL=https://your-backend-url.onrender.com
   ```

6. Click "Deploy"
7. Note your frontend URL (e.g., `https://sales-insight.vercel.app`)

### Update Backend CORS

After deploying frontend, update backend's `ALLOWED_ORIGINS` environment variable in Render to include your Vercel URL.

## Local Development Setup

1. Clone repository:
   ```bash
   git clone <your-repo-url>
   cd sales-insight-automator
   ```

2. Create `.env` file:
   ```bash
   cp .env.example .env
   # Edit .env with your actual credentials
   ```

3. Start with Docker Compose:
   ```bash
   docker-compose up --build
   ```

4. Access:
   - Frontend: http://localhost:3000
   - Backend: http://localhost:8000
   - API Docs: http://localhost:8000/docs

## Gmail SMTP Setup

1. Enable 2-Factor Authentication on your Google account
2. Go to [App Passwords](https://myaccount.google.com/apppasswords)
3. Generate new app password for "Mail"
4. Use this password in `SMTP_PASSWORD` environment variable

## Testing the Deployment

1. Visit your frontend URL
2. Upload the `sales_q1_2026.csv` file
3. Enter your email address
4. Click "Analyze & Send"
5. Check your email for the AI-generated summary

## Monitoring

- **Render**: Check logs in Render dashboard
- **Vercel**: Check deployment logs and analytics
- **API Health**: Visit `https://your-backend-url/health`

## Troubleshooting

### Backend Issues

- Check Render logs for errors
- Verify all environment variables are set
- Test API endpoints using Swagger docs at `/docs`

### Frontend Issues

- Check browser console for errors
- Verify `VITE_API_URL` points to correct backend
- Check CORS configuration in backend

### Email Not Sending

- Verify SMTP credentials
- Check Gmail security settings
- Review backend logs for email errors

## Security Checklist

- ✅ Environment variables stored securely
- ✅ CORS configured with specific origins
- ✅ Rate limiting enabled
- ✅ File size limits enforced
- ✅ Input validation on all endpoints
- ✅ HTTPS enabled on production
