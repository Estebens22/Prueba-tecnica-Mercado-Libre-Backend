from fastapi import FastAPI
from app.routes.items import router as items_router

app = FastAPI(
    title="ML Items API",
    version="1.0.0"
)

app.include_router(items_router, prefix="/items", tags=["Items"])


@app.get("/")
def health_check():
    return {"status": "ok"}