
from sqlalchemy.orm import sessionmaker
from sqlalchemy import create_engine

db_url = "postgresql+psycopg2://darshanjain:141407@localhost:5432/Samyak_db"
engine = create_engine(db_url)
SessionLocal =  sessionmaker(autoflush=False, bind = engine, autocommit = False)