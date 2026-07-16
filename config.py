from pathlib import Path
from dotenv import load_dotenv
import os

BASE_DIR = Path(__file__).resolve().parent

load_dotenv(BASE_DIR / ".env")

# ------------------ PATHS ------------------

STORAGE_DIR = BASE_DIR / "storage"

LOG_DIR = BASE_DIR / "logs"

DB_PATH = STORAGE_DIR / "bot_data.db"

USER_DATA_DIR = STORAGE_DIR / "bitrix_profile"

# ------------------ BITRIX ------------------

BITRIX_URL = os.getenv(
    "BITRIX_URL",
    "https://crm82.rk.gov.ru/bizproc/userprocesses/?login=yes"
)

CHECK_INTERVAL = int(
    os.getenv("CHECK_INTERVAL", "180")
)

# ------------------ MAX ------------------

MAX_BOT_TOKEN = os.getenv("MAX_BOT_TOKEN")

MAX_API_URL = f"https://platform-api2.max.ru/bot{MAX_BOT_TOKEN}"

# ------------------ SECURITY ------------------

DEFAULT_ADMIN_PASSWORD = os.getenv(
    "DEFAULT_ADMIN_PASSWORD",
    "Bitrix24Admin"
)

# ------------------ HTTP ------------------

REQUEST_TIMEOUT = int(
    os.getenv("REQUEST_TIMEOUT", "20")
)

MAX_RETRIES = int(
    os.getenv("MAX_RETRIES", "3")
)

RETRY_DELAY = int(
    os.getenv("RETRY_DELAY", "2")
)

# ------------------ LOGGING ------------------

LOG_LEVEL = os.getenv(
    "LOG_LEVEL",
    "INFO"
)