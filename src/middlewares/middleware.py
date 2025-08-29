import time
from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.middleware.trustedhost import TrustedHostMiddleware
from src.cores.loggingfile.logging import logger
from src.utils.responseHandler import Response_error


def register_middleware(app: FastAPI):

    @app.middleware("http")
    async def log_requests(request: Request, call_next):
        start_time = time.time()

        try:
            response = await call_next(request)
        except Exception as e:
            logger.error(
                f"Unhandled Error: {request.method} {request.url.path} "
                f"from {request.client.host}:{request.client.port} - {e}",
                exc_info=True
            )
            return Response_error(
                 "Internal Server Error",
                status_code=500
            )

        process_time = time.time() - start_time
        logger.info(
            f"{request.client.host}:{request.client.port} "
            f"{request.method} {request.url.path} "
            f"Status: {response.status_code} "
            f"Time: {process_time:.3f}s"
        )

        return response


    app.add_middleware(
        CORSMiddleware,
        allow_origins=["*"],
        allow_methods=["*"],
        allow_headers=["*"],
        allow_credentials=True,
    )

    # Trusted Host middleware
    # app.add_middleware(
    #     TrustedHostMiddleware,
    #     allowed_hosts=["localhost", "127.0.0.1", "bookly-api-dc03.onrender.com", "0.0.0.0"],
    # )
