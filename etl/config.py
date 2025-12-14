# Load environment variables

import os
from dotenv import load_dotenv

load_dotenv()

DATABASE_URL = os.getenv("DATABASE_URL")
GOOGLE_SHEET_NAME = "Titanic Dataset"
