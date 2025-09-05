import os
from dotenv import load_dotenv

# load dari file .env
load_dotenv()

MONGO_URI = os.getenv("MONGO_URI")
DB_NAME = os.getenv("DB_NAME", "marketing_db")
COLLECTION_NAME = os.getenv("COLLECTION_NAME", "companies")
