from fastapi import HTTPException
from typing import Generic, TypeVar, Optional, Any
from pydantic import BaseModel 

T = TypeVar("T")

class SuccessResponse(BaseModel, Generic[T]): 
    success: bool = True
    message: str
    data: Optional[T] = None


def Response_success(data: Any = None, message: str = "Success"):
    """Return success response - FastAPI will auto-convert to JSON"""
    return {
        "success": True,
        "data": data,
        "message": message
    }

def Response_error(message: str, status_code: int = 400):
    """Raise HTTPException with structured error - BEST for production"""
    raise HTTPException(
        status_code=status_code,
        detail={
            "success": False,
            "message": message
        }
    )
