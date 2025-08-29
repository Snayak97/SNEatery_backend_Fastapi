from fastapi import FastAPI
from contextlib import asynccontextmanager
import uvicorn
from fastapi.exceptions import RequestValidationError
from src.utils.exceptionsHandler import validation_exception_handler,global_exception_handler
from src.middlewares.middleware import register_middleware
from src.db.dbConnect import engine,Base,check_db_connection
from src.cores.loggingfile.logging import logger



# model
# Base.metadata.create_all(engine)

@asynccontextmanager
async def lifespan(app: FastAPI):
    check_db_connection() 
    yield
    logger.info("Application shutting down...")

app = FastAPI(lifespan=lifespan)

register_middleware(app)

# Register global error handlers
app.add_exception_handler(RequestValidationError, validation_exception_handler)
app.add_exception_handler(Exception, global_exception_handler)

@app.get("/")
def read_root():
    return {"message": "Hello, Soumya!"}
