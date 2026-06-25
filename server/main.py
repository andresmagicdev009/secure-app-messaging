from fastapi import FastAPI
from routers.auth import router as auth_router

app = FastAPI(title="Secure Messaging API", version="0.1.0")

# INVESTIGA: include_router — cómo FastAPI monta múltiples routers en una sola app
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
