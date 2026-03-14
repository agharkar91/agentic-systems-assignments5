from db import engine
from sqlalchemy import  insert, select
from tables import students
import json


# creates new student record in the students table
def insert_student(name: str, age: int, city: str):
    # create an insert statement
    sqlInsert = insert(students).values(name=name, age=age, city=city)
    # execute the statement
    with engine.connect() as conn:
        conn.execute(sqlInsert)
        conn.commit()

# get all students from the students table
def fetch_all_students():
    with engine.connect() as conn:
        result = conn.execute(students.select()).fetchall()
        return result

# update city of a student based on name
def update_student_city(name: str, city: str):
    with engine.connect() as conn:
        sqlUpdate = students.update().where(students.c.name == name).values(city=city)
        conn.execute(sqlUpdate)
        conn.commit()
    
# delete record whose age < 20
def delete_students_by_age(age: int):
    with engine.connect() as conn:
        sqlDelete = students.delete().where(students.c.age < age)
        conn.execute(sqlDelete)
        conn.commit()