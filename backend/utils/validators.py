from fastapi import UploadFile, HTTPException
import re
import logging

logger = logging.getLogger(__name__)

ALLOWED_EXTENSIONS = {'.csv', '.xlsx', '.xls'}
EMAIL_REGEX = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'


def validate_email(email: str) -> bool:
    if not email or not isinstance(email, str):
        return False
    
    return bool(re.match(EMAIL_REGEX, email.strip()))


def validate_file(file: UploadFile, max_size_mb: int = 10):
    if not file.filename:
        raise HTTPException(status_code=400, detail="No filename provided")
    
    file_ext = '.' + file.filename.split('.')[-1].lower()
    if file_ext not in ALLOWED_EXTENSIONS:
        raise HTTPException(
            status_code=400,
            detail=f"Invalid file type. Allowed types: {', '.join(ALLOWED_EXTENSIONS)}"
        )
    
    allowed_content_types = [
        'text/csv',
        'application/vnd.ms-excel',
        'application/vnd.openxmlformats-officedocument.spreadsheetml.sheet'
    ]
    
    if file.content_type not in allowed_content_types:
        logger.warning(f"Unexpected content type: {file.content_type}")
    
    logger.info(f"File validation passed: {file.filename}")
