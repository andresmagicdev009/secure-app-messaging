import sqlite3

from fastapi import FastAPI

DB_PATH = "secure_chat.db"


# INVESTIGA: generadores con yield — por qué FastAPI/Depends requiere yield en vez de return
def get_db():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON;")
    try:
        yield conn
    finally:
        conn.close()


app = FastAPI(title="Secure Messaging API", version="0.1.0")

# INVESTIGA: include_router — cómo FastAPI monta múltiples routers en una sola app
from routers.auth import router as auth_router
app.include_router(auth_router)


@app.get("/")
def root():
    return {"status": "ok"}


@app.get("/health")
def health():
    return {"status": "healthy"}


if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
