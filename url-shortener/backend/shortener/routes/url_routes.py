from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from shortener.services.url_service import URLService
from shortener.db.database import init_db

init_db()

router = APIRouter(prefix="/urls", tags=["URLs"])
service = URLService()

class ShortenRequest(BaseModel):
    url: str

@router.post("/shorten")
def shorten_url(req: ShortenRequest):
    if not req.url.startswith(("http://", "https://")):
        raise HTTPException(status_code=400, detail="Invalid URL format")
    url = service.create_short_url(req.url)
    return {"short_code": url.short_code, "short_url": f"http://localhost:8000/{url.short_code}", "original_url": url.original_url}

@router.get("/{short_code}")
def redirect_url(short_code: str):
    url = service.get_url(short_code)
    if not url:
        raise HTTPException(status_code=404, detail="URL not found")
    service.increment_clicks(short_code)
    return {"url": url.original_url}

@router.get("/stats/{short_code}")
def get_stats(short_code: str):
    url = service.get_stats(short_code)
    if not url:
        raise HTTPException(status_code=404, detail="URL not found")
    return {"short_code": url.short_code, "original_url": url.original_url, "clicks": url.click_count, "created_at": url.created_at}
