from fastapi import FastAPI, HTTPException, Query
from models import Course, Student, Enrollment, Rating
from database import courses, students, enrollments, ratings
from utils import find_course, find_student, find_enrollment, recommend_courses

app = FastAPI()

# ---------------- HOME ----------------
@app.get("/")
def home():
    return {"message": "Online Course Platform API Running 🚀"}

# ---------------- COURSES ----------------

@app.post("/courses", status_code=201)
def add_course(course: Course):
    courses.append(course)
    return course

@app.get("/courses")
def get_courses(
    level: str = None,
    sort_by: str = None,
    page: int = 1,
    limit: int = 5
):
    result = courses

    if level:
        result = [c for c in result if c.level.lower() == level.lower()]

    if sort_by == "price":
        result.sort(key=lambda x: x.price)
    elif sort_by == "rating":
        result.sort(key=lambda x: x.rating, reverse=True)

    start = (page - 1) * limit
    end = start + limit

    return result[start:end]

@app.get("/courses/{course_id}")
def get_course(course_id: int):
    course = find_course(course_id)
    if not course:
        raise HTTPException(status_code=404, detail="Course not found")
    return course

@app.get("/courses/count")
def count_courses():
    return {"total_courses": len(courses)}

@app.put("/courses/{course_id}")
def update_course(course_id: int, updated: Course):
    for i, c in enumerate(courses):
        if c.id == course_id:
            courses[i] = updated
            return updated
    raise HTTPException(status_code=404)

@app.delete("/courses/{course_id}")
def delete_course(course_id: int):
    course = find_course(course_id)
    if not course:
        raise HTTPException(status_code=404)
    courses.remove(course)
    return {"message": "Deleted"}

# ---------------- STUDENTS ----------------

@app.post("/students", status_code=201)
def add_student(student: Student):
    students.append(student)
    return student

@app.put("/students/{student_id}")
def update_student(student_id: int, updated: Student):
    for i, s in enumerate(students):
        if s.id == student_id:
            students[i] = updated
            return updated
    raise HTTPException(status_code=404)

@app.delete("/students/{student_id}")
def delete_student(student_id: int):
    student = find_student(student_id)
    if not student:
        raise HTTPException(status_code=404)
    students.remove(student)
    return {"message": "Deleted"}

# ---------------- WORKFLOW ----------------

@app.post("/enroll")
def enroll(enrollment: Enrollment):
    if not find_student(enrollment.student_id):
        raise HTTPException(status_code=404, detail="Student not found")

    course = find_course(enrollment.course_id)
    if not course:
        raise HTTPException(status_code=404, detail="Course not found")

    enrollments.append(enrollment)
    course.students_enrolled += 1

    return {"message": "Enrolled successfully"}

@app.put("/progress")
def update_progress(enrollment: Enrollment):
    e = find_enrollment(enrollment.student_id, enrollment.course_id)
    if not e:
        raise HTTPException(status_code=404)

    e.progress = enrollment.progress

    if e.progress == 100:
        e.completed = True

    return {"message": "Progress updated"}

@app.post("/complete")
def complete_course(enrollment: Enrollment):
    e = find_enrollment(enrollment.student_id, enrollment.course_id)
    if not e:
        raise HTTPException(status_code=404)

    e.completed = True
    e.progress = 100

    return {"message": "Course completed"}

@app.get("/student/{student_id}/courses")
def student_courses(student_id: int):
    return [e for e in enrollments if e.student_id == student_id]

# ---------------- ADVANCED ----------------

@app.get("/courses/search")
def search_courses(keyword: str):
    return [c for c in courses if keyword.lower() in c.title.lower()]

@app.post("/courses/{course_id}/rate")
def rate_course(course_id: int, rating_data: Rating):
    course = find_course(course_id)
    if not course:
        raise HTTPException(status_code=404)

    ratings.setdefault(course_id, []).append(rating_data.rating)
    course.rating = sum(ratings[course_id]) / len(ratings[course_id])

    return {"message": "Rating added"}

@app.get("/recommend/{student_id}")
def recommend(student_id: int):
    return recommend_courses(student_id)

@app.get("/courses/trending")
def trending():
    return sorted(courses, key=lambda x: x.students_enrolled, reverse=True)

@app.get("/courses/browse")
def browse(
    keyword: str = None,
    sort_by: str = None,
    page: int = 1,
    limit: int = 5
):
    result = courses

    if keyword:
        result = [c for c in result if keyword.lower() in c.title.lower()]

    if sort_by == "rating":
        result.sort(key=lambda x: x.rating, reverse=True)

    start = (page - 1) * limit
    end = start + limit

    return result[start:end]