from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.routers import courses, students


app = FastAPI()


app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"]
)


app.include_router(courses.router)
app.include_router(students.router)