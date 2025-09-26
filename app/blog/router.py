from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.utils.db import get_db
from app.utils.helper import is_authenticated
from app.blog.dtos import BlogSchema
from app.blog.controller import create_blog, get_blog, update_blog, delete_blog
from app.blog.models import User

api_blog = APIRouter(prefix="/blog")

@api_blog.post("/")
def createBlog(body: BlogSchema, db: Session = Depends(get_db), user: User = Depends(is_authenticated)):
    return create_blog(body, db, user)


@api_blog.get("/")
def getAllBlog(blog_id: int=None,db: Session = Depends(get_db)):
    return get_blog(db , blog_id)


@api_blog.put("/")
def updateBlog(blog_id: int, body: BlogSchema, db: Session = Depends(get_db), user: User = Depends(is_authenticated)):
    return update_blog(blog_id, body, db, user)


@api_blog.delete("/{blog_id}")
def deleteBlog(blog_id: int, db: Session = Depends(get_db), user: User = Depends(is_authenticated)):
    return delete_blog(blog_id, db, user)
