import logging
from logging.handlers import RotatingFileHandler
from pathlib import Path

# Define log directory
BASE_DIR = Path(__file__).resolve().parent.parent
LOG_DIR = BASE_DIR / "logs"

LOG_DIR.mkdir(exist_ok=True)

LOG_FILE = LOG_DIR / "app.log"

# Configure rotating log handler
file_handler = RotatingFileHandler(
    LOG_FILE,
    maxBytes=1_000_000,
    backupCount=3,
    encoding="utf-8"
)

# Configure log format
formatter = logging.Formatter(
    "%(asctime)s - %(levelname)s - %(message)s"
)

file_handler.setFormatter(formatter)

# Configure application logger
logger = logging.getLogger("student_api")
logger.setLevel(logging.INFO)
logger.addHandler(file_handler)

logger.propagate = False