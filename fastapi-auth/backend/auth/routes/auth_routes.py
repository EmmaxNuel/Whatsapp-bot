from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, EmailStr
from auth.services.auth_service import AuthService
from auth.db.database import init_db

init_db()

router = APIRouter(prefix="/auth", tags=["Authentication"])
service = AuthService()

class RegisterRequest(BaseModel):
    username: str
    email: str
    password: str

class LoginRequest(BaseModel):
    username: str
    password: str

@router.post("/register")
def register(req: RegisterRequest):
    existing = service.db.execute("SELECT * FROM users WHERE username = ?", (req.username,)).fetchone()
    if existing:
        raise HTTPException(status_code=409, detail="Username already exists")
    user = service.register(req.username, req.email, req.password)
    return {"id": user.id, "username": user.username, "email": user.email, "message": "User registered successfully"}

@router.post("/login")
def login(req: LoginRequest):
    user = service.login(req.username, req.password)
    if not user:
        raise HTTPException(status_code=401, detail="Invalid credentials")
    return {"id": user.id, "username": user.username, "email": user.email, "message": "Login successful"}

@router.get("/users/{user_id}")
def get_user(user_id: int):
    user = service.get_user(user_id)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    return {"id": user.id, "username": user.username, "email": user.email}
