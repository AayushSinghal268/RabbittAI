# Project Structure

```
sales-insight-automator/
├── .github/
│   └── workflows/
│       └── ci.yml                 # GitHub Actions CI/CD pipeline
├── backend/
│   ├── services/
│   │   ├── __init__.py
│   │   ├── ai_service.py         # Google Gemini integration
│   │   ├── email_service.py      # SMTP email delivery
│   │   └── file_processor.py     # CSV/Excel processing
│   ├── utils/
│   │   ├── __init__.py
│   │   └── validators.py         # Input validation utilities
│   ├── __init__.py
│   ├── Dockerfile                # Backend container configuration
│   ├── main.py                   # FastAPI application entry point
│   └── requirements.txt          # Python dependencies
├── frontend/
│   ├── src/
│   │   ├── App.css              # Application styles
│   │   ├── App.jsx              # Main React component
│   │   ├── index.css            # Global styles
│   │   └── main.jsx             # React entry point
│   ├── .eslintrc.cjs            # ESLint configuration
│   ├── Dockerfile               # Frontend container configuration
│   ├── index.html               # HTML template
│   ├── nginx.conf               # Nginx configuration for production
│   ├── package.json             # Node.js dependencies
│   └── vite.config.js           # Vite build configuration
├── .env.example                 # Environment variables template
├── .gitignore                   # Git ignore rules
├── DEPLOYMENT.md                # Deployment instructions
├── docker-compose.yml           # Multi-container orchestration
├── PROJECT_STRUCTURE.md         # This file
├── README.md                    # Project documentation
├── render.yaml                  # Render deployment configuration
├── sales_q1_2026.csv           # Sample test data
└── vercel.json                  # Vercel deployment configuration
```

## Component Overview

### Backend (`/backend`)

**main.py**
- FastAPI application setup
- CORS middleware configuration
- Rate limiting with SlowAPI
- API endpoints definition
- Health check endpoint

**services/file_processor.py**
- Reads CSV and Excel files using pandas
- Extracts summary statistics
- Validates data integrity
- Prepares data for AI analysis

**services/ai_service.py**
- Integrates with Google Gemini API
- Generates professional narrative summaries
- Formats prompts for optimal AI responses
- Handles AI API errors

**services/email_service.py**
- SMTP email delivery using aiosmtplib
- HTML and plain text email formatting
- Professional email templates
- Async email sending

**utils/validators.py**
- Email format validation
- File type and size validation
- Input sanitization
- Security checks

### Frontend (`/frontend`)

**src/App.jsx**
- Main React component
- File upload handling
- Form validation
- API communication with axios
- Real-time feedback (loading/success/error states)

**src/App.css**
- Modern, responsive design
- Gradient backgrounds
- Smooth animations
- Mobile-friendly layout

### Infrastructure

**docker-compose.yml**
- Orchestrates backend and frontend containers
- Environment variable management
- Service dependencies
- Health checks

**Dockerfile (Backend)**
- Python 3.11 slim base image
- Optimized layer caching
- Production-ready configuration

**Dockerfile (Frontend)**
- Multi-stage build (build + nginx)
- Optimized static asset serving
- Minimal production image

**.github/workflows/ci.yml**
- Automated testing on PRs
- Linting for both backend and frontend
- Docker image builds
- Integration tests

## Data Flow

1. **User uploads file** → Frontend validates file type/size
2. **Form submission** → Frontend sends multipart/form-data to backend
3. **Backend receives** → Validates and saves file temporarily
4. **File processing** → Extracts data and calculates statistics
5. **AI analysis** → Sends data to Gemini API for summary generation
6. **Email delivery** → Sends formatted summary to recipient
7. **Response** → Returns success message to frontend
8. **Cleanup** → Removes temporary files

## Security Layers

1. **Rate Limiting**: Prevents API abuse (configurable requests/period)
2. **File Validation**: Type, size, and content checks
3. **Input Sanitization**: Email and data validation
4. **CORS Protection**: Whitelist allowed origins
5. **Environment Variables**: Secure credential storage
6. **HTTPS**: Enforced in production deployments

## API Endpoints

- `GET /` - Root endpoint with API info
- `GET /health` - Health check
- `POST /api/analyze` - Main analysis endpoint
- `GET /docs` - Swagger/OpenAPI documentation
- `GET /redoc` - ReDoc documentation
