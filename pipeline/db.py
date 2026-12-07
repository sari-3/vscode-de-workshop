import os

from dotenv import load_dotenv
from sqlalchemy import URL, create_engine


def get_engine():
    """A SQLAlchemy engine for the database named in .env."""
    load_dotenv()
    url = URL.create(
        "postgresql+psycopg",
        username=os.environ["PGUSER"],
        password=os.environ["PGPASSWORD"],
        host=os.environ["PGHOST"],
        port=int(os.environ["PGPORT"]),
        database=os.environ["PGDATABASE"],
    )
    return create_engine(url)
