from ast import List

from fastapi import FastAPI, HTTPException, Depends
from pydantic import BaseModel, Field, field_validator 
from db_operations import delete_students_by_age, fetch_all_students, insert_student, update_student_city
from tables import create_tables
from sqlalchemy.exc import IntegrityError
import json

app = FastAPI()

@app.get("/hellodbops")
def hello_db_ops():
    return {"message": "Hello, Database Operations!"}

# create database and table on startup
@app.on_event("startup")
def startup_event():
    create_tables()

class Student(BaseModel):
    name: str
    age: int 
    city: str = Field(default=None, description="City can be null")

    @field_validator("age")
    @classmethod
    def validate_age(cls, value):
        if value < 18:
            raise HTTPException(status_code=400,detail="Age must be greater than or equal to 18")
        return value

@app.post("/create_students")
def create_student(student: Student):
    try:
        studentVal= Student(name=student.name, age=student.age, city=student.city)
        insert_student(name=studentVal.name, age=studentVal.age, city=studentVal.city)
        return {"message": "Student created successfully!"}
    except IntegrityError as e:
        raise HTTPException(status_code=400, detail=str(e))

@app.get("/get_students")
def get_students():
    students = json.dumps(fetch_all_students(), default=str)  # Convert to JSON string
    response = json.loads(students)  # Convert back to Python list of dictionaries
    return response # Return as JSON response

@app.post("/update_student_city")
def update_city(student:Student):
    try:
        if(student.name.find("Rahul") != -1):
            update_student_city(name=student.name, city=student.city)
            return {"message": "Student city updated successfully!"}
        else:
            raise HTTPException(status_code=400, detail="Only Rahul's city can be updated")
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

# example : delete_student?age=19
@app.delete("/delete_student")
def delete_student():
    try:
            delete_students_by_age(20)
            return {"message": "Students with age less than 20 deleted successfully!"}
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))