from db import engine
from sqlalchemy import CheckConstraint, MetaData, Table, Column, Integer, String

metadata = MetaData() # metadata object stores the schema/structure of the table.

# students table
# id (integer, primary key), name (string), age (integer), city (string)
students = Table(
    "students", 
    metadata, 
    Column("id", Integer, primary_key=True), 
    Column("name", String, unique=True, nullable=False), 
    Column("age", Integer, nullable=False), 
    Column("city", String, nullable=True),
    CheckConstraint("age >=18", name="age_check")
)



def create_tables():
    metadata.create_all(engine)

