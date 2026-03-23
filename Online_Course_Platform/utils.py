from database import courses, students, enrollments

# Find course
def find_course(course_id: int):
    for course in courses:
        if course.id == course_id:
            return course
    return None

# Find student
def find_student(student_id: int):
    for student in students:
        if student.id == student_id:
            return student
    return None

# Find enrollment
def find_enrollment(student_id: int, course_id: int):
    for e in enrollments:
        if e.student_id == student_id and e.course_id == course_id:
            return e
    return None

# Recommendation logic (simple AI)
def recommend_courses(student_id: int):
    enrolled_course_ids = [
        e.course_id for e in enrollments if e.student_id == student_id
    ]

    recommended = [
        c for c in courses if c.id not in enrolled_course_ids
    ]

    # Sort by rating (high to low)
    recommended.sort(key=lambda x: x.rating, reverse=True)

    return recommended[:3]