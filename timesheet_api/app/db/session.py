from sqlalchemy import create_engine
from sqlalchemy.orm import  sessionmaker
import os

DATABASE_URL = os.environ.get('DATABASE_URL')

engine = create_engine(
    DATABASE_URL,
    pool_size=5,
    max_overflow=5,
    pool_timeout=30
)

SessionLocal = sessionmaker(
    bind=engine,
    autoflush=False,
    autocommit=False
)