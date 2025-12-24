from sqlalchemy.engine import create_engine
from sqlalchemy.ext.declarative import  declarative_base
from sqlalchemy.orm import sessionmaker, DeclarativeBase, Session

DB_URL = 'postgresql://postgres:admin@localhost/fastapi_ii8'
engine = create_engine(DB_URL)
SessionLocal =sessionmaker(bind=engine)

Base = declarative_base()


