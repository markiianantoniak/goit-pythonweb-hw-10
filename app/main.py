from fastapi import FastAPI
from .db import Base, engine
from .routers import contacts

app = FastAPI(
    title="Contacts API",
    description="REST API для зберігання та управління контактами",
    version="1.0.0",
)

Base.metadata.create_all(bind=engine)

app.include_router(contacts.router)

@app.get("/", tags=["health"])
def health():
    return {"status": "ok"}
