from sqlalchemy import Column, Integer, String, ForeignKey
from app.utils.db import Base

# -------- USER MODEL --------

class User(Base):

    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    username = Column(String, unique=True, nullable=False)
    email = Column(String, unique=True, nullable=False)
    password = Column(String, nullable=False)

# -------- BLOG MODEL --------

class Blog(Base):

    __tablename__ = "blogs"
    
    id = Column(Integer, primary_key=True)
    title = Column(String, nullable=False)
    content = Column(String, nullable=False)
    header_image = Column(String, nullable=False)
    user_id = Column(Integer, ForeignKey("users.id"))
