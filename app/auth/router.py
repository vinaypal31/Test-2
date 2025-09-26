from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.utils.db import get_db
from app.auth.dtos import UserSchema,LoginSchema
from app.auth.authcontroller import register_user,login_user
from app.blog.models import User
from app.utils.helper import is_authenticated


api_auth = APIRouter(prefix="/blog")

@api_auth.post("/register")
def register(body:UserSchema, db: Session = Depends(get_db)):
  return register_user(body,db)

@api_auth.post("/login")
def login(body:LoginSchema, db: Session = Depends(get_db)):
    return login_user(body,db)