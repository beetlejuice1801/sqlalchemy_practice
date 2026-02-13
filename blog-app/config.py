import os
from pathlib import Path
from sqlalchemy import URL

BASE_DIR = Path(__file__).resolve().parent

# SQLA_DB_URL = "postgresql+psycopg://app:password@localhost:5432/blog"
SQLA_DB_URL = URL.create(
    drivername="postgresql+psycopg",
    username="myapp",
    password="pass",
    host="localhost",
    port=5432,
    database="dbapp",
)
SQLA_DB_URL_ASYNC = SQLA_DB_URL.set(
    drivername="postgresql+asyncpg",
)


SQLA_DB_ECHO = False

if os.getenv("SQLA_DB_ECHO") == "1":
    SQLA_DB_ECHO = True

SQLA_POOL_SIZE = 50
SQLA_MAX_OVERFLOW = 0
