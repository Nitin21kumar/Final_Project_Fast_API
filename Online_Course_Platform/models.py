from pydantic import BaseModel, Field, EmailStr
from typing import Optional

# Course Model
class Course(BaseModel):
    id: int
    title: str
    instructor: str
    price: float = Field(gt=0)
    level: str  # Beginner / Intermediate / Advanced
    rating: float = 0.0
    students_enrolled: int = 0

# Student Model
class Student(BaseModel):
    id: int
    name: str
    email: EmailStr

# Enrollment Model
class Enrollment(BaseModel):
    student_id: int
    course_id: int
    progress: int = Field(default=0, ge=0, le=100)
    completed: bool = False

# Rating Model
class Rating(BaseModel):
    rating: float = Field(ge=1, le=5)