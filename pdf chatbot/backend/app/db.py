from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base


MYSQL_USER = "root"
MYSQL_PASSWORD = ""  
MYSQL_HOST = "localhost"
MYSQL_DB = "pdf_app"

DATABASE_URL = f"mysql+pymysql://{MYSQL_USER}:{MYSQL_PASSWORD}@{MYSQL_HOST}/{MYSQL_DB}"

engine = create_engine(DATABASE_URL, echo=True)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
