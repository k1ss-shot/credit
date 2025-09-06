from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base


database_url = 'postgresql://postgres:12345@localhost:5432/credit'


engine = create_engine(database_url)

SessionLocal = sessionmaker(expire_on_commit=False, bind=engine)

Base = declarative_base()