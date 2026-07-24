from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from shortener.routes.url_routes import router as url_router

app = FastAPI(title="URL Shortener API", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3001"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(url_router)

@app.get("/")
def root():
    return {"message": "URL Shortener API is running"}
