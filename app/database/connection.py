from sqlalchemy import create_engine
from sqlalchemy import text
import psycopg2

from app.core.config import settings

database_url = (
    f"postgresql://{settings.DB_USER}:"
    f"{settings.DB_PASSWORD}@"
    f"{settings.DB_HOST}:"
    f"{settings.DB_PORT}/"
    f"{settings.DB_NAME}"
)

engine =create_engine(database_url)


def test_database_connection():
    with engine.connect() as connection:
        result = connection.execute(text("select 1"))
        print("Connect to DB")

test_database_connection()