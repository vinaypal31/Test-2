from fastapi import FastAPI
from app.utils.db import db_init , Base
from app.blog.router import api_blog
from app.auth.router import api_auth


app=FastAPI()
app.include_router(api_blog)
app.include_router(api_auth)

Base.metadata.create_all(bind=db_init)

@app.get("/test")
def home():
    return {"message":"welcome to blog"}
