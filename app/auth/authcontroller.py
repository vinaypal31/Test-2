from fastapi import HTTPException,status
from passlib.context import CryptContext
import jwt
from app.auth.dtos import UserSchema,LoginSchema
from app.blog.models import User
from sqlalchemy.orm import Session
from datetime import datetime,timezone,timedelta


# ------------user-----------------


pwd_context=CryptContext(schemes=["bcrypt"],deprecated="auto")

def get_password_hassed(password):
    return pwd_context.hash(password)

# ---------register/create user-----------

def register_user(body:UserSchema,db:Session):
    existing_user=db.query(User).filter(User.username==body.username).first()

    if existing_user:
        raise HTTPException(status_code=status.HTTP_409_CONFLICT,detail="user already exist for this username ")
    
    hp=get_password_hassed(body.password)

    newUser=User(
        username=body.username,
        email=body.email,
        password=hp
    )

    db.add(newUser)
    db.commit()
    db.refresh(newUser)

    return {"status":"ok","user":newUser}

# ---------------------login user--------------------


SECRET_KEY="TYUIK345678DSVBN56789ODHSFGHJK890OJN"
ALGORITHM="HS256"
ACCESS_TOKEN_EXPIRE_MINUTES=30

def verify_password(plain_password,hasshed_password):
    return pwd_context.verify(plain_password,hasshed_password)

def get_user_by_username(username:str,db:Session):
    user=db.query(User).filter(User.username==username).first()
    if not user:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail="user not found")
    
    return user

def login_user(body:LoginSchema,db:Session):
    existing_user=get_user_by_username(body.username,db)
    if not existing_user:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail="user not found for this username")
    
    varify_pass=verify_password(body.password,existing_user.password)
    if not varify_pass:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail="password not found")
    
    expire= datetime.now(timezone.utc)+timedelta(minutes=30)
    token=jwt.encode({"username":existing_user.username,"exp":expire},SECRET_KEY,algorithm=ALGORITHM)
    return {"token":token,"message":"you loggedin successfully"}