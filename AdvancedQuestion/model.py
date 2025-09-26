from sqlalchemy import Column, Integer, String, Float, ForeignKey, Date
from app.utils.db import Base 

class Course(Base):
    __tablename__ = "courses"
    
    id = Column(Integer, primary_key=True)
    name = Column(String, unique=True, nullable=False)
    description = Column(String, nullable=False)



class Batch(Base):
    __tablename__ = "batches"
    
    id = Column(Integer, primary_key=True)
    name = Column(String, nullable=False)
    course_id = Column(Integer, ForeignKey("courses.id"))


class Student(Base):
    __tablename__ = "students"
    
    id = Column(Integer, primary_key=True)
    name = Column(String, nullable=False)
    email = Column(String, unique=True, nullable=False)
    batch_id = Column(Integer, ForeignKey("batches.id"))


class Fee(Base):
    __tablename__ = "fees"
    
    id = Column(Integer, primary_key=True)
    student_id = Column(Integer, ForeignKey("students.id"))
    total_amount = Column(Float, nullable=False)
    paid_amount = Column(Float, default=0)
    due_amount = Column(Float, nullable=False)
    installment_no = Column(Integer, default=1)
    due_date = Column(Date, nullable=True)