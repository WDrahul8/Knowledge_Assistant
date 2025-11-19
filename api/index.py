from fastapi import FastAPI
from fastapi.responses import JSONResponse
import logging
import traceback

logging.basicConfig(level=logging.DEBUG)
logger = logging.getLogger("vercel_wrapper")

try:
    from backend.app import app
    logger.debug("Successfully imported app from backend.app")
except Exception as e:
    logger.exception("Failed to import app — creating fallback")
    app = FastAPI()
    
    @app.get("/")
    def import_error():
        return {"error": "app import failed", "details": str(e)}

@app.get("/health")
def health():
    return {"status": "ok"}

# Vercel handler
handler = app
