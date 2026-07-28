"""
SOON AI Enterprise
Logging Configuration
"""

import logging
from logging.handlers import RotatingFileHandler
from pathlib import Path


# ----------------------------------------
# Logs Directory
# ----------------------------------------

LOG_DIR = Path("logs")
LOG_DIR.mkdir(exist_ok=True)

LOG_FILE = LOG_DIR / "soon_ai.log"


# ----------------------------------------
# Formatter
# ----------------------------------------

LOG_FORMAT = (
    "%(asctime)s | "
    "%(levelname)s | "
    "%(name)s | "
    "%(message)s"
)

formatter = logging.Formatter(LOG_FORMAT)


# ----------------------------------------
# File Handler
# ----------------------------------------

file_handler = RotatingFileHandler(
    LOG_FILE,
    maxBytes=5 * 1024 * 1024,
    backupCount=5,
    encoding="utf-8",
)

file_handler.setFormatter(formatter)


# ----------------------------------------
# Console Handler
# ----------------------------------------

console_handler = logging.StreamHandler()
console_handler.setFormatter(formatter)


# ----------------------------------------
# Root Logger
# ----------------------------------------

logging.basicConfig(
    level=logging.INFO,
    handlers=[
        file_handler,
        console_handler,
    ],
)


# ----------------------------------------
# Helper
# ----------------------------------------

def get_logger(name: str) -> logging.Logger:
    return logging.getLogger(name)