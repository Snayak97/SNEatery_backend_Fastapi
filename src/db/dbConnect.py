from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from src.cores.config import Config
from src.cores.loggingfile.logging import logger



# database connect
engine = create_engine(
    Config.DATABASE_URL,
    pool_pre_ping=True,   
    pool_size=10,         
    max_overflow=20,       
    echo=False             
)


# session
SessionLocal = sessionmaker(bind=engine,autocommit=False,autoflush=False)

# base declaration
Base = declarative_base()

# Check DB connection
def check_db_connection():
    try:
        with engine.connect() as connection:
           logger.info("Database connection successful!")
    except Exception as e:
        logger.error(f"Database connection failed: {e}", exc_info=True)


def get_db():
    db=SessionLocal()
    try:
        yield db
    finally:
        db.close()
