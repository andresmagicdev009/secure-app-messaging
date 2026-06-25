from pydantic import BaseModel, Field


class UserRegisterRequest(BaseModel):
    # INVESTIGA: Pydantic Field() — parámetros min_length, max_length, pattern
    # El `pattern` usa regex. ¿Qué significa r'^[a-zA-Z0-9_]+$'?
    username: str = Field(..., min_length=3, max_length=20, pattern=r"^[a-zA-Z0-9_]+$")
    password: str = Field(..., min_length=6)


class RegisterResponseData(BaseModel):
    username: str
    created_at: str


class RegisterResponse(BaseModel):
    # INVESTIGA: Pydantic BaseModel — cómo anidar modelos (RegisterResponseData dentro de este)
    status: str
    message: str
    data: RegisterResponseData


class ErrorResponse(BaseModel):
    status: str
    error_code: str
    message: str
