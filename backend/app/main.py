
from fastapi import FastAPI
from app.api.routes_upload import router as upload_router

app = FastAPI(
    title="AI Technical Documentation Assistant"
)

@app.get("/")
def home():
    return {
        "message": "AI Documentation Assistant is running"
    }

@app.get("/health")
def health():
    return {"status": "ok"}

# Connect Upload API
app.include_router(
    upload_router,
    prefix="/api/documents",
    tags=["Documents"]
)

