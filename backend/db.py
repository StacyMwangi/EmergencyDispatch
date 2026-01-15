from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, DeclarativeBase
from typing import Generator
import os


class Base(DeclarativeBase):
	pass


# SQLite database - use absolute path
db_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "emergency_dispatch.db")
DATABASE_URL = f"sqlite:///{db_path.replace(chr(92), '/')}"

engine = create_engine(
	DATABASE_URL,
	connect_args={"check_same_thread": False},
	echo=True
)

SessionLocal = sessionmaker(bind=engine, autoflush=False, autocommit=False)


def get_db() -> Generator:
	db = SessionLocal()
	try:
		yield db
	finally:
		db.close()


