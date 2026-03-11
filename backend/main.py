from fastapi import FastAPI, File, UploadFile, Form, HTTPException, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from slowapi import Limiter, _rate_limit_exceeded_handler
from slowapi.util import get_remote_address
from slowapi.errors import RateLimitExceeded
import os
from dotenv import load_dotenv
from pathlib import Path
import logging

from services.file_processor import FileProcessor
from services.ai_service import AIService
from services.email_service import EmailService
from utils.validators import validate_email, validate_file

load_dotenv()

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

limiter = Limiter(key_func=get_remote_address)

app = FastAPI(
    title="Sales Insight Automator API",
    description="AI-powered sales data analysis and email delivery system",
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc"
)

app.state.limiter = limiter
app.add_exception_handler(RateLimitExceeded, _rate_limit_exceeded_handler)

allowed_origins = os.getenv("ALLOWED_ORIGINS", "http://localhost:3000").split(",")
app.add_middleware(
    CORSMiddleware,
    allow_origins=allowed_origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

file_processor = FileProcessor()
ai_service = AIService()
email_service = EmailService()

UPLOAD_DIR = Path("uploads")
UPLOAD_DIR.mkdir(exist_ok=True)


@app.get("/health")
async def health_check():
    return {"status": "healthy", "service": "Sales Insight Automator"}


@app.post("/api/analyze", tags=["Analysis"])
@limiter.limit(f"{os.getenv('RATE_LIMIT_REQUESTS', '10')}/{os.getenv('RATE_LIMIT_PERIOD', '60')}second")
async def analyze_sales_data(
    request: Request,
    file: UploadFile = File(..., description="CSV or Excel file containing sales data"),
    email: str = Form(..., description="Recipient email address")
):
    temp_file_path = None
    
    try:
        if not validate_email(email):
            raise HTTPException(status_code=400, detail="Invalid email address")
        
        max_size_mb = int(os.getenv("MAX_FILE_SIZE_MB", "10"))
        validate_file(file, max_size_mb)
        
        temp_file_path = UPLOAD_DIR / f"temp_{file.filename}"
        with open(temp_file_path, "wb") as buffer:
            content = await file.read()
            buffer.write(content)
        
        logger.info(f"Processing file: {file.filename} for email: {email}")
        
        data_summary = file_processor.process_file(temp_file_path)
        
        ai_summary = await ai_service.generate_summary(data_summary)
        
        await email_service.send_summary_email(email, ai_summary, file.filename)
        
        logger.info(f"Successfully processed and sent summary to {email}")
        
        return JSONResponse(
            status_code=200,
            content={
                "success": True,
                "message": f"Analysis complete! Summary sent to {email}",
                "preview": ai_summary[:200] + "..." if len(ai_summary) > 200 else ai_summary
            }
        )
    
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error processing request: {str(e)}")
        raise HTTPException(status_code=500, detail=f"Processing error: {str(e)}")
    
    finally:
        if temp_file_path and temp_file_path.exists():
            temp_file_path.unlink()


@app.get("/", tags=["Root"])
async def root():
    return {
        "service": "Sales Insight Automator",
        "version": "1.0.0",
        "docs": "/docs",
        "health": "/health"
    }


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
