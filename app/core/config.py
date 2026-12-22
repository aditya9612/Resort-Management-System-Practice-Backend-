
import os
from pathlib import Path
from dotenv import load_dotenv

# Find the project root directory
BASE_DIR = Path(__file__).resolve().parents[2]

# Load the .env file from the project root
ENV_FILE = BASE_DIR / ".env"
load_dotenv(dotenv_path=ENV_FILE)

DATABASE_URL = os.getenv("DATABASE_URL")

if not DATABASE_URL:
    raise ValueError(
        f"DATABASE_URL is missing. Check your .env file at: {ENV_FILE}"
    )
