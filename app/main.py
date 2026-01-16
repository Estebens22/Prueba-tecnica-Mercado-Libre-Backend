from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.routes.items import router as items_router

app = FastAPI(title="ML Items API")

# -----------------------------
# CORS
# -----------------------------
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",  # Vite
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# -----------------------------
# Routes
# -----------------------------
app.include_router(items_router, prefix="/items")


@app.get("/")
def health_check():
    return {"status": "ok"}