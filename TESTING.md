# Testing Guide

## Manual Testing

### 1. Local Testing with Docker

```bash
# Start the application
docker-compose up --build

# In another terminal, test the health endpoint
curl http://localhost:8000/health

# Expected response:
# {"status":"healthy","service":"Sales Insight Automator"}
```

### 2. Frontend Testing

1. Open browser to http://localhost:3000
2. You should see the Sales Insight Automator interface
3. Test file upload:
   - Click "Choose CSV or Excel file"
   - Select `sales_q1_2026.csv`
   - File name should appear on the button
4. Enter a valid email address
5. Click "Analyze & Send"
6. Watch for:
   - Loading spinner appears
   - Button shows "Processing..."
   - Success message appears
   - Preview of summary is shown

### 3. API Testing with Swagger

1. Open http://localhost:8000/docs
2. Click on `POST /api/analyze`
3. Click "Try it out"
4. Upload `sales_q1_2026.csv`
5. Enter your email
6. Click "Execute"
7. Check response:
   - Status code: 200
   - Response body contains success message

### 4. API Testing with cURL

```bash
# Test the analyze endpoint
curl -X POST "http://localhost:8000/api/analyze" \
  -H "Content-Type: multipart/form-data" \
  -F "file=@sales_q1_2026.csv" \
  -F "email=your-email@example.com"
```

### 5. Email Verification

1. Check your inbox for email from configured SMTP address
2. Verify email contains:
   - Professional formatting
   - File name reference
   - AI-generated summary with:
     - Key highlights
     - Detailed analysis
     - Insights and recommendations
   - Timestamp
   - Proper HTML rendering

## Automated Testing

### Backend Tests

Create `backend/test_main.py`:

```python
from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

def test_health_check():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "healthy"

def test_root_endpoint():
    response = client.get("/")
    assert response.status_code == 200
    assert "service" in response.json()
```

Run tests:
```bash
cd backend
pip install pytest httpx
pytest test_main.py
```

### Frontend Tests

The CI/CD pipeline automatically tests:
- ESLint validation
- Build process
- Docker image creation

## Error Testing

### 1. Invalid File Type

Upload a `.txt` or `.pdf` file:
- Expected: Error message "Invalid file type"
- Status: 400 Bad Request

### 2. File Too Large

Upload a file > 10MB:
- Expected: Error message about file size
- Status: 400 Bad Request

### 3. Invalid Email

Enter invalid email formats:
- `notanemail`
- `missing@domain`
- `@example.com`

Expected: Error message "Invalid email address"

### 4. Rate Limiting

Make more than 10 requests in 60 seconds:
- Expected: 429 Too Many Requests
- Message: Rate limit exceeded

Test with:
```bash
for i in {1..15}; do
  curl -X POST "http://localhost:8000/api/analyze" \
    -F "file=@sales_q1_2026.csv" \
    -F "email=test@example.com"
  echo "Request $i"
done
```

### 5. Missing Environment Variables

1. Stop containers: `docker-compose down`
2. Remove a required env var from `.env`
3. Start containers: `docker-compose up`
4. Expected: Service fails to start with clear error message

## Performance Testing

### Load Testing with Apache Bench

```bash
# Install Apache Bench
# Ubuntu: sudo apt-get install apache2-utils
# Mac: brew install httpd

# Test health endpoint
ab -n 1000 -c 10 http://localhost:8000/health

# Expected:
# - All requests succeed
# - Average response time < 100ms
```

### File Processing Performance

Test with different file sizes:
- Small: 10 rows (~1KB)
- Medium: 1,000 rows (~100KB)
- Large: 10,000 rows (~1MB)

Expected processing times:
- Small: < 5 seconds
- Medium: < 10 seconds
- Large: < 30 seconds

## Security Testing

### 1. CORS Testing

```bash
# Test from unauthorized origin
curl -X POST "http://localhost:8000/api/analyze" \
  -H "Origin: http://malicious-site.com" \
  -F "file=@sales_q1_2026.csv" \
  -F "email=test@example.com"

# Expected: CORS error or blocked request
```

### 2. SQL Injection Testing

Try uploading CSV with malicious content:
```csv
Date,Product_Category
'; DROP TABLE users; --,Electronics
```

Expected: Data processed safely, no SQL execution

### 3. XSS Testing

Enter email with script tags:
```
<script>alert('xss')</script>@example.com
```

Expected: Validation fails, email rejected

## CI/CD Testing

The GitHub Actions workflow automatically:

1. **Lints backend code** with flake8
2. **Checks formatting** with black
3. **Lints frontend code** with ESLint
4. **Builds both Docker images**
5. **Validates docker-compose configuration**

To trigger:
```bash
git checkout -b test-branch
git push origin test-branch
# Create PR to main branch
```

## Production Testing Checklist

Before deploying to production:

- [ ] All environment variables configured
- [ ] SMTP credentials tested and working
- [ ] Gemini API key valid and has quota
- [ ] CORS origins include production URLs
- [ ] Rate limiting configured appropriately
- [ ] File size limits appropriate for use case
- [ ] HTTPS enabled on both frontend and backend
- [ ] Health check endpoint responding
- [ ] Swagger docs accessible
- [ ] Test email delivery end-to-end
- [ ] Monitor logs for errors
- [ ] Test from multiple devices/browsers
- [ ] Verify mobile responsiveness

## Monitoring in Production

### Backend Monitoring

Check Render logs:
```bash
# Via Render CLI
render logs -s sales-insight-backend

# Or view in Render dashboard
```

Watch for:
- 500 errors
- Rate limit hits
- Email delivery failures
- AI API errors

### Frontend Monitoring

Check Vercel analytics:
- Page load times
- Error rates
- User geography
- Device types

### Email Delivery Monitoring

Track:
- Successful sends
- Failed sends
- Bounce rates
- Delivery times

## Troubleshooting Common Issues

### Issue: Email not received

1. Check backend logs for SMTP errors
2. Verify SMTP credentials
3. Check spam folder
4. Test with different email provider
5. Verify SMTP port and TLS settings

### Issue: AI summary is generic

1. Check if file data is being parsed correctly
2. Verify Gemini API key is valid
3. Review prompt in `ai_service.py`
4. Check API quota limits

### Issue: File upload fails

1. Verify file size < 10MB
2. Check file extension (.csv, .xlsx, .xls)
3. Ensure file is not corrupted
4. Check backend logs for specific error

### Issue: Rate limit too restrictive

1. Adjust `RATE_LIMIT_REQUESTS` in `.env`
2. Adjust `RATE_LIMIT_PERIOD` in `.env`
3. Restart containers
4. Consider IP whitelisting for trusted users
