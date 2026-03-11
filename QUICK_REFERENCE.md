# Quick Reference Guide

## 🚀 Quick Start Commands

### First Time Setup
```bash
# Windows
setup.bat

# Linux/Mac
chmod +x setup.sh
./setup.sh
```

### Manual Setup
```bash
# 1. Copy environment template
cp .env.example .env

# 2. Edit .env with your credentials
# Required: GEMINI_API_KEY, SMTP_* variables

# 3. Start everything
docker-compose up --build

# 4. Access application
# Frontend: http://localhost:3000
# Backend: http://localhost:8000
# Docs: http://localhost:8000/docs
```

## 🔑 Essential Environment Variables

```bash
# AI Service
GEMINI_API_KEY=your_key_here

# Email Service
SMTP_HOST=smtp.gmail.com
SMTP_PORT=587
SMTP_USER=your_email@gmail.com
SMTP_PASSWORD=your_app_password
SMTP_FROM=your_email@gmail.com

# Security
RATE_LIMIT_REQUESTS=10
RATE_LIMIT_PERIOD=60
ALLOWED_ORIGINS=http://localhost:3000
```

## 📡 API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/` | Root endpoint with API info |
| GET | `/health` | Health check |
| POST | `/api/analyze` | Upload file and analyze |
| GET | `/docs` | Swagger documentation |
| GET | `/redoc` | ReDoc documentation |

## 🐳 Docker Commands

```bash
# Start services
docker-compose up

# Start in background
docker-compose up -d

# Rebuild and start
docker-compose up --build

# Stop services
docker-compose down

# View logs
docker-compose logs -f

# View specific service logs
docker-compose logs -f backend
docker-compose logs -f frontend

# Restart a service
docker-compose restart backend
```

## 🧪 Testing Commands

```bash
# Test health endpoint
curl http://localhost:8000/health

# Test analyze endpoint
curl -X POST "http://localhost:8000/api/analyze" \
  -F "file=@sales_q1_2026.csv" \
  -F "email=your-email@example.com"

# Run backend tests
cd backend
pip install pytest httpx
pytest

# Run frontend linting
cd frontend
npm run lint
```

## 🔧 Development Commands

### Backend
```bash
cd backend

# Create virtual environment
python -m venv venv

# Activate (Windows)
venv\Scripts\activate

# Activate (Linux/Mac)
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Run development server
uvicorn main:app --reload

# Format code
black .

# Lint code
flake8 .
```

### Frontend
```bash
cd frontend

# Install dependencies
npm install

# Run development server
npm run dev

# Build for production
npm run build

# Preview production build
npm run preview

# Lint code
npm run lint
```

## 🌐 Deployment Quick Reference

### Backend (Render)
1. Connect GitHub repo
2. Set root directory: `backend`
3. Build command: `pip install -r requirements.txt`
4. Start command: `uvicorn main:app --host 0.0.0.0 --port $PORT`
5. Add environment variables

### Frontend (Vercel)
1. Connect GitHub repo
2. Set root directory: `frontend`
3. Build command: `npm run build`
4. Output directory: `dist`
5. Add environment variable: `VITE_API_URL`

## 🔒 Security Quick Checks

```bash
# Check for exposed secrets
git log --all --full-history --source -- .env

# Verify .gitignore
cat .gitignore | grep .env

# Test rate limiting
for i in {1..15}; do curl http://localhost:8000/health; done

# Test CORS
curl -H "Origin: http://malicious.com" http://localhost:8000/health
```

## 📊 File Format Requirements

### CSV Format
```csv
Date,Product_Category,Region,Units_Sold,Unit_Price,Revenue,Status
2026-01-05,Electronics,North,150,1200,180000,Shipped
```

### Excel Format
- Supported: `.xlsx`, `.xls`
- Max size: 10MB
- First row should be headers

## 🐛 Troubleshooting Quick Fixes

### Backend won't start
```bash
# Check logs
docker-compose logs backend

# Verify environment variables
docker-compose config

# Rebuild
docker-compose up --build backend
```

### Frontend won't connect to backend
```bash
# Check VITE_API_URL
echo $VITE_API_URL

# Verify CORS settings in backend
# Check ALLOWED_ORIGINS in .env

# Rebuild frontend
docker-compose up --build frontend
```

### Email not sending
```bash
# Test SMTP connection
python -c "import smtplib; smtplib.SMTP('smtp.gmail.com', 587).starttls()"

# Check backend logs for errors
docker-compose logs backend | grep -i email

# Verify SMTP credentials in .env
```

### AI summary fails
```bash
# Verify Gemini API key
curl -H "x-goog-api-key: YOUR_KEY" \
  https://generativelanguage.googleapis.com/v1/models

# Check backend logs
docker-compose logs backend | grep -i gemini

# Verify API quota
# Visit: https://makersuite.google.com/app/apikey
```

## 📱 Browser Testing

### Supported Browsers
- Chrome/Edge (latest)
- Firefox (latest)
- Safari (latest)
- Mobile browsers

### Test Checklist
- [ ] File upload works
- [ ] Email validation works
- [ ] Loading state displays
- [ ] Success message shows
- [ ] Error messages clear
- [ ] Responsive on mobile

## 🔗 Important Links

- **Gemini API**: https://makersuite.google.com/app/apikey
- **Gmail App Passwords**: https://myaccount.google.com/apppasswords
- **Docker Docs**: https://docs.docker.com/
- **FastAPI Docs**: https://fastapi.tiangolo.com/
- **React Docs**: https://react.dev/

## 💡 Pro Tips

1. **Use Gmail App Passwords**: More reliable than regular passwords
2. **Monitor Logs**: Always check logs when debugging
3. **Test Locally First**: Before deploying to production
4. **Keep Secrets Safe**: Never commit .env files
5. **Use Health Checks**: Monitor service availability
6. **Rate Limit Wisely**: Adjust based on expected traffic
7. **Backup Data**: Keep sample files for testing
8. **Document Changes**: Update README when modifying

## 📞 Getting Help

1. Check logs: `docker-compose logs -f`
2. Review documentation in repository
3. Test with sample data: `sales_q1_2026.csv`
4. Verify environment variables
5. Check API documentation: `/docs`
