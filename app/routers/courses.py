from fastapi import APIRouter, HTTPException, status
from app.database import get_connection
from app.schemas import Course

router = APIRouter(
    prefix="/courses",
    tags=["Courses"]
)


# GET all courses
@router.get("/")
def get_courses():
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute(
        "SELECT id, name, instructor, status FROM courses"
    )

    courses = cursor.fetchall()

    cursor.close()
    connection.close()

    return [
        {
            "id": course[0],
            "name": course[1],
            "instructor": course[2],
            "status": course[3]
        }
        for course in courses
    ]


# GET one course by ID
@router.get("/{course_id}")
def get_course(course_id: int):
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute(
        """
        SELECT id, name, instructor, status
        FROM courses
        WHERE id = %s
        """,
        (course_id,)
    )

    course = cursor.fetchone()

    cursor.close()
    connection.close()

    if not course:
        raise HTTPException(
            status_code=404,
            detail="Course not found"
        )

    return {
        "id": course[0],
        "name": course[1],
        "instructor": course[2],
        "status": course[3]
    }


# GET courses by status
@router.get("/filter/")
def filter_courses(status: str):
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute(
        """
        SELECT id, name, instructor, status
        FROM courses
        WHERE status = %s
        """,
        (status,)
    )

    courses = cursor.fetchall()

    cursor.close()
    connection.close()

    return [
        {
            "id": course[0],
            "name": course[1],
            "instructor": course[2],
            "status": course[3]
        }
        for course in courses
    ]


# POST create a course
@router.post("/", status_code=status.HTTP_201_CREATED)
def create_course(course: Course):
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute(
        """
        INSERT INTO courses (name, instructor, status)
        VALUES (%s, %s, %s)
        RETURNING id
        """,
        (
            course.name,
            course.instructor,
            course.status
        )
    )

    course_id = cursor.fetchone()[0]

    connection.commit()

    cursor.close()
    connection.close()

    return {
        "id": course_id,
        "name": course.name,
        "instructor": course.instructor,
        "status": course.status
    }


# DELETE a course
@router.delete("/{course_id}")
def delete_course(course_id: int):
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute(
        "SELECT id FROM courses WHERE id = %s",
        (course_id,)
    )

    course = cursor.fetchone()

    if not course:
        cursor.close()
        connection.close()

        raise HTTPException(
            status_code=404,
            detail="Course not found"
        )

    cursor.execute(
        "DELETE FROM courses WHERE id = %s",
        (course_id,)
    )

    connection.commit()

    cursor.close()
    connection.close()

    return {
        "message": "Course deleted successfully"
    }