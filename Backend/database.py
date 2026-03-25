from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

db_url = "postgresql+psycopg2://postgres:Deadspider%40123@localhost:5432/dj_db"
#The orginal password was "Deadspider@123" but I have encoded it to "Deadspider%40123" because the "@" symbol is a special character in URLs and needs to be percent-encoded to be used in the database URL.
engine = create_engine(db_url)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()