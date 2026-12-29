"""FastAPI application entry point. Run with: uvicorn roboracle.main:app"""

from fastapi import FastAPI

from roboracle import __version__
from roboracle.config import settings

app = FastAPI(title=settings.app_name, version=__version__)


@app.get("/health")
def health() -> dict[str, str]:
    """Liveness check: answers as long as the process is up."""
    return {"status": "ok", "version": __version__}
