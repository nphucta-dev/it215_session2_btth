"""
Method | Endpoint              | Mục đích
-------|-----------------------|--------------------------------------------
GET    | /health               | Kiểm tra hệ thống đang chạy
GET    | /courses              | Lấy toàn bộ danh sách khóa học
GET    | /courses/{course_id}  | Xem chi tiết 1 khóa học theo ID
"""

from fastapi import FastAPI, HTTPException

app = FastAPI()

courses = [
    {"id": 1, "code": "PY101", "name": "Python Basic",   "level": "beginner",     "price": 1500000},
    {"id": 2, "code": "FA101", "name": "FastAPI Basic",  "level": "beginner",     "price": 2000000},
    {"id": 3, "code": "DB201", "name": "MySQL Mastery",  "level": "intermediate", "price": 1800000},
]


# API 1: Kiểm tra hệ thống
@app.get("/health")
def health_check():
    return {"message": "API is running"}


# API 2: Lấy danh sách khóa học
@app.get("/courses")
def get_all_courses():
    return {
        "message": "Danh sách khóa học",
        "total": len(courses),
        "data": courses
    }


# API 3: Xem chi tiết khóa học theo ID
@app.get("/courses/{course_id}")
def get_course_by_id(course_id: int):
    # Bẫy 1: ID không hợp lệ
    if course_id <= 0:
        raise HTTPException(
            status_code=400,
            detail="course_id phải là số nguyên dương"
        )

    # Tìm khóa học trong list
    for course in courses:
        if course["id"] == course_id:
            return {
                "message": "Chi tiết khóa học",
                "data": course
            }

    # Bẫy 2: Không tìm thấy
    raise HTTPException(
        status_code=404,
        detail=f"Không tìm thấy khóa học với id = {course_id}"
    )