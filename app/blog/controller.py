from fastapi import HTTPException, status
from sqlalchemy.orm import Session
from app.blog.models import Blog
from app.blog.dtos import BlogSchema
from app.blog.models import User

def create_blog(body: BlogSchema, db: Session, user: User):
    existing = db.query(Blog).filter(Blog.title == body.title, Blog.user_id == user.id).first()
    if existing:
      raise HTTPException(status_code=400, detail="You already created a blog with this title")


    blog = Blog(title=body.title,
                content=body.content,
                header_image=body.header_image,
                user_id=user.id)
    
    db.add(blog)
    db.commit()
    db.refresh(blog)
    
    return {"status":"ok","message":"blog has been created","blog":blog}


def get_blog( db: Session,blog_id: int=None):
    if blog_id:
    
        blog = db.query(Blog).filter(Blog.id == blog_id).first()
        if not blog:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Blog not found")
        return blog
    
    else:
        return db.query(Blog).all()
    

def update_blog(blog_id: int, body: BlogSchema, db: Session, user: User):
    blog = db.query(Blog).filter(Blog.id == blog_id, Blog.user_id == user.id).first()
    if not blog:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Blog not found or you are not authorized")
    
    blog.title = body.title
    blog.content = body.content
    blog.header_image = body.header_image

    db.commit()
    db.refresh(blog)
    return {"status":"ok","message":"blog has been updated successfully","blog":blog}


def delete_blog(blog_id: int, db: Session, user: User):
    blog = db.query(Blog).filter(Blog.id == blog_id, Blog.user_id == user.id).first()
    if not blog:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Blog not found or you are not authorized")
    db.delete(blog)
    db.commit()

    return {"status": "OK", "message": "Blog deleted successfully"}