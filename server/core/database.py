from pathlib import Path
from sqlalchemy import create_engine
from contextlib import contextmanager
from sqlalchemy.orm import DeclarativeBase, sessionmaker

class Base(DeclarativeBase):
    pass

BASE_DIR = Path(__file__).resolve().parent
engine = create_engine(f'sqlite:///{BASE_DIR}/database.db', echo=False)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
@contextmanager
def db_session():
    with SessionLocal() as session:
        yield session

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()