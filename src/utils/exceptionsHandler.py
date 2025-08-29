from fastapi import Request
from fastapi.responses import JSONResponse
from fastapi.exceptions import RequestValidationError


from src.cores.loggingfile.logging import logger



async def validation_exception_handler(request: Request, exc: RequestValidationError):
    """Handle validation errors globally"""
    logger.warning(f"Validation error on {request.url}: {exc.errors()}")
    return JSONResponse(
        status_code=422,
        content={
            "success": False,
            "message": "Validation failed",
            "errors": [f"{'.'.join(map(str, err['loc']))}: {err['msg']}" for err in exc.errors()]
        }
    )

async def global_exception_handler(request: Request, exc: Exception):
    """Handle unexpected errors globally"""
    logger.error(f"Unexpected error on {request.url}: {str(exc)}", exc_info=True)
    return JSONResponse(
        status_code=500,
        content={
            "success": False,
            "message": "Internal server error"
        }
    )

