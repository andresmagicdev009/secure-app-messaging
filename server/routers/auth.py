from fastapi import APIRouter, Depends, HTTPException, status

from database import get_db
from schemas.user import UserRegisterRequest, RegisterResponse, ErrorResponse
from services.auth_service import register_user

# INVESTIGA: APIRouter — diferencia con app directamente, para qué sirve el prefijo y tags
router = APIRouter(prefix="/api/v1", tags=["auth"])


@router.post(
    "/register",
    response_model=RegisterResponse,
    status_code=status.HTTP_201_CREATED,
)
def register(payload: UserRegisterRequest, db=Depends(get_db)):
    # INVESTIGA: Depends() en FastAPI — qué es inyección de dependencias y cómo get_db encaja aquí
    # INVESTIGA: por qué get_db necesita ser un generador (yield) para funcionar con Depends

    result = register_user(db, payload)

    if result is None:
        # INVESTIGA: HTTPException — status_code 409 Conflict vs 400 Bad Request, cuándo usar cada uno
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail={
                "status": "error",
                "error_code": "USERNAME_ALREADY_EXISTS",
                "message": "El nombre de usuario ya está en uso.",
            },
        )

    return result
