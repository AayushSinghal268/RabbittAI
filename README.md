# Sales Insight Automator

A secure, containerized application that processes sales data files and generates AI-powered summaries delivered via email.

## Architecture Overview

- **Frontend**: React SPA with real-time feedback
- **Backend**: FastAPI with secured endpoints
- **AI Engine**: Google Gemini API for data analysis
- **Email Service**: SMTP integration
- **Documentation**: Auto-generated Swagger/OpenAPI

## Quick Start with Docker

```bash
# 1. Copy environment template
cp .env.example .env

# 2. Fill in your API keys in .env

# 3. Start the entire stack
docker-compose up --build

# 4. Access the application
# Frontend: http://localhost:3000
# Backend API: http://localhost:8000
# Swagger Docs: http://localhost:8000/docs
```

## Local Development

### Backend
```bash
cd backend
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
uvicorn main:app --reload
```

### Frontend
```bash
cd frontend
npm install
npm run dev
```

## Security Features

### How We Secured the Endpoints

1. **Rate Limiting (SlowAPI)**
   - Configurable request limits per IP address
   - Default: 10 requests per 60 seconds
   - Prevents brute force and DDoS attacks
   - Returns 429 status code when limit exceeded

2. **File Validation**
   - Strict file type checking (.csv, .xlsx, .xls only)
   - File size limit enforcement (max 10MB)
   - Content-type validation
   - Prevents malicious file uploads

3. **CORS Protection**
   - Whitelist-based origin validation
   - Configurable allowed origins via environment
   - Prevents unauthorized cross-origin requests
   - Credentials support for authenticated requests

4. **Input Sanitization**
   - Email format validation using regex
   - Data type validation with Pydantic
   - SQL injection prevention through pandas
   - XSS protection in email templates

5. **Environment Variables**
   - All sensitive data in .env files
   - Never committed to version control
   - Separate configs for dev/prod
   - API keys and credentials isolated

6. **HTTPS Enforcement**
   - Production deployments use HTTPS only
   - Secure cookie flags in production
   - TLS for SMTP connections

## Environment Variables

See `.env.example` for all required configuration. Key variables:

- `GEMINI_API_KEY`: Google Gemini API key
- `SMTP_*`: Email service configuration
- `RATE_LIMIT_*`: API rate limiting settings

## CI/CD Pipeline

GitHub Actions workflow automatically:
- Validates code on PRs to main
- Runs linting checks
- Builds Docker images
- Runs tests

## Live Deployment

- **Frontend**: Deployed on Vercel
- **Backend**: Deployed on Render
- **Swagger Docs**: Available at backend URL + `/docs`

## Testing

Use the provided `sales_q1_2026.csv` file for testing the upload functionality.

## Tech Stack

- **Frontend**: React, Vite, Axios
- **Backend**: FastAPI, Python 3.11
- **AI**: Google Gemini API
- **Containerization**: Docker, Docker Compose
- **CI/CD**: GitHub Actions
