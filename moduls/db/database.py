from sqlalchemy.orm import sessionmaker, DeclarativeBase
from sqlalchemy import create_engine
import os

engine = create_engine(os.getenv("DATABASE_URL"), echo=True)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

class Base(DeclarativeBase):
    pass