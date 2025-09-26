from pydantic import BaseModel
from datetime import date


class CourseSchema(BaseModel):

    name : str
    description : str


class BatchSchema(BaseModel):

    name : str
    course_id : int


class StudentSchema(BaseModel):

    name : str
    email : str
    batch_id : int

class FeeShema(BaseModel):

    student_id : int
    total_amount : float
    paid_amount : float = 0
    due_amount : float
    installment_no : int = 1
    due_date : None
