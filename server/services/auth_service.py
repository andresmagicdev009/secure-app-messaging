import sqlite3
from passlib.context import CryptContext

from schemas.user import UserRegisterRequest, RegisterResponse, RegisterResponseData

# INVESTIGA: CryptContext de passlib — qué hace `schemes=["bcrypt"]` y para qué sirve `deprecated="auto"`
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")


def hash_password(plain_password: str) -> str:
    # INVESTIGA: pwd_context.hash() — por qué bcrypt es seguro frente a MD5/SHA1 para contraseñas
    return pwd_context.hash(plain_password)


def register_user(db: sqlite3.Connection, payload: UserRegisterRequest) -> RegisterResponse:
    # PASO 1: Validar que no exista un usuario con el mismo username en la base de datos
    # INVESTIGA: sqlite3 — fetchone() vs fetchall(), qué retorna cuando no hay resultados
    existing = db.execute(
        "SELECT id FROM users WHERE username = ?", (payload.username,)
    ).fetchone()

    if existing:
        # INVESTIGA: Cómo lanzar errores HTTP personalizados desde un servicio (vs desde el router)
        # Pista: retornar None y manejarlo en el router, o lanzar una excepción custom
        return None

    # PASO 2: Hashear la contraseña — NUNCA guardar texto plano
    password_hash = hash_password(payload.password)

    # PASO 3: Insertar el nuevo usuario en la base de datos
    # INVESTIGA: SQL parametrizado con ? — por qué previene SQL Injection vs f-strings
    cursor = db.execute(
        "INSERT INTO users (username, password_hash) VALUES (?, ?)",
        (payload.username, password_hash),
    )
    db.commit()

    # PASO 4: Recuperar el usuario recién creado para obtener created_at generado por SQLite
    # INVESTIGA: cursor.lastrowid — qué contiene después de un INSERT
    new_user = db.execute(
        "SELECT username, created_at FROM users WHERE id = ?", (cursor.lastrowid,)
    ).fetchone()

    return RegisterResponse(
        status="success",
        message="Usuario registrado exitosamente.",
        data=RegisterResponseData(
            username=new_user["username"],
            created_at=new_user["created_at"],
        ),
    )
