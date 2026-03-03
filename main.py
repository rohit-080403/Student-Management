from fastapi import FastAPI , HTTPException
from pydantic import BaseModel
from typing import Optional
from date import date
from uuid import uuid4
from pydantic import Field, EmailStr, field_validator
import json


app = FastAPI(
  title="Student Management API",
  description="Version 1 – Basic CRUD System for Students, Subjects, and Scores",
  version="1.0.0"
)

try:
    with open('data.json', 'r', encoding='utf-8') as file:
        
        data = json.load(file)

    print(data)
    print(type(data))

except FileNotFoundError:
    print("Error: The file 'data.json' was not found.")
except json.JSONDecodeError:
    print("Error: Failed to decode JSON from the file. Check for invalid JSON syntax.")

class StudentCreate(BaseModel):
    full_name: str = Field(..., description="Full name of the student",gt =2, lt=100, example="John Doe")

    date_of_birth: date = Field(..., description="Date of birth of the student", example="2000-01-01")

    gender: str = Field(..., description="  Your gender", example="Male")
    email: EmailStr = Field(..., description="Email address of the student", example="rahulgupta@gmail.com")
                            
    admission_date: date = Field(..., description="Admission date of the student", example="2022-09-01")

    current_grade: str = Field(..., description="Current grade of the student", example="12th")

    section: str = Field(..., description="Section of the student", example="A")

    acadmic_year: str = Field(..., description="Academic year of the student", example="2022-2023")

    enrollment_status: str = Field(default="active", description="Enrollment status of the student" , example="active")

    @field_validator("date_of_birth")
    @classmethod
    def validate_date_of_birth(cls, value):
        if value >= date.today():
            raise ValueError("Date of birth must be in the past.")
        return value
    
    @field_validator("admission_date")
    @classmethod
    def admission_date_validator(cls, value):
        if value > date.today():
            raise ValueError("Admission date cannot be in the future.")
        return value
    
  class StudentUpdate(BaseModel):
    full_name: Optional[str] = Field(None, description="Full name of the student",gt =2, lt=100, example="John Doe")

    gender: Optional[str] = Field(None, description="Gender of the student", example="Male")

    email: Optional[EmailStr] = Field(None, description="Email address of the student", example="rahulgupta@gmail.com")

    current_grade: Optional[str] = Field(None, description="Current grade of the student", example="12th")

    section: Optional[str] = Field(None, description="Section of the student", example="A")

    acadmic_year: Optional[str] = Field(None, description="Academic year of the student", example="2022-2023")

    enrollment_status: Optional[str] = Field(None, description="Enrollment status of the student" , example="active")



class StudentResponse(StudentCreate):
    student_id: str = Field(..., description="Unique identifier for the student", example="STU00480")

# STUDENT ROUTES

# ─────────────────────────────────────────────
# Root
# ─────────────────────────────────────────────
@app.get("/", tags=["Root"])
def root():
    return {
        "message": "Student Management API v1",
        "docs": "/docs",
        "redoc": "/redoc"
    }




