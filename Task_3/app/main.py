from fastapi import FastAPI, Request, status
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse

from app.api.endpoints.auth import router as auth_router
from app.core.config import settings
from app.db.database import Base, engine

Base.metadata.create_all(bind=engine)


app = FastAPI(
    title=settings.APP_NAME,
    version="1.0.0",
    description="Production-oriented secure authentication REST API.",
)


app.include_router(auth_router)


@app.exception_handler(RequestValidationError)
async def validation_exception_handler(
    request: Request,
    exc: RequestValidationError,
) -> JSONResponse:
    """
    Return a clean response for request validation errors.
    """

    return JSONResponse(
        status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
        content={
            "detail": "Validation error",
            "errors": exc.errors(),
        },
    )


@app.get("/")
def root() -> dict[str, str]:
    """
    Health check endpoint.
    """

    return {"message": "Secure Authentication API is running"}


@app.get("/health")
def health_check() -> dict[str, str]:
    """
    Application health check.
    """

    return {"status": "healthy"}
