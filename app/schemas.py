from pydantic import BaseModel


class Course(BaseModel):
    name: str
    instructor: str
    status: str


class Student(BaseModel):
    name: str
    email: str
    major: str


