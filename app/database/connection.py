from sqlalchemy import create_engine
from sqlalchemy import text
from sqlalchemy.orm import sessionmaker
import psycopg2

from app.core.config import settings

database_url = (
    f"postgresql+psycopg2://{settings.DB_USER}:"
    f"{settings.DB_PASSWORD}@"
    f"{settings.DB_HOST}:"
    f"{settings.DB_PORT}/"
    f"{settings.DB_NAME}"   
)

engine =create_engine(database_url,
                      pool_size=10,
                      max_overflow=20,
                      pool_timeout=30,
                      pool_recycle=1800,
                      pool_pre_ping=True
                      )


def test_database_connection():
    print(database_url)
    with engine.connect() as connection:
        result = connection.execute(text("select 1"))
        print("Connect to DB")

test_database_connection()