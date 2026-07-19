from pathlib import Path
from app.config import settings

MAX_UPLOAD_SIZE = settings.MAX_UPLOAD_SIZE

# Allowed extensions
ALLOWED_EXTENSIONS = {
    ".pdf",
    ".doc",
    ".docx",
    ".xls",
    ".xlsx",
    ".ppt",
    ".pptx",
    ".png",
    ".jpg",
    ".jpeg",
}

# 50 MB
MAX_UPLOAD_SIZE = 50 * 1024 * 1024


def validate_extension(filename: str) -> bool:
    """
    Check if file extension is allowed.
    """
    extension = Path(filename).suffix.lower()
    return extension in ALLOWED_EXTENSIONS


def validate_size(file_size: int) -> bool:
    """
    Check if file size is within the allowed limit.
    """
    return file_size <= MAX_UPLOAD_SIZE