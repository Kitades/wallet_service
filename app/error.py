from pydantic import BaseModel


class ErrorType(BaseModel):
    type: str
    description: str | None = None


class ErrorResponse(BaseModel):
    error: ErrorType