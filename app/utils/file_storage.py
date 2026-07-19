from pathlib import Path
import shutil
import uuid

from fastapi import UploadFile

from app.config import settings


UPLOAD_DIR = Path(settings.UPLOAD_DIR)
UPLOAD_DIR.mkdir(parents=True, exist_ok=True)


def save_upload_file(file: UploadFile) -> tuple[str, str]:
    """
    Save uploaded file and return:
    (generated_filename, storage_path)
    """

    extension = Path(file.filename).suffix.lower()

    generated_name = f"{uuid.uuid4()}{extension}"

    destination = UPLOAD_DIR / generated_name

    with destination.open("wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    return generated_name, str(destination)