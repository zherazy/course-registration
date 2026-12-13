def register_course(
    student_id,
    course_id,
    capacity,
    current_enrolment,
    existing_registrations,
):
    """
    Attempt to register a student for a course.

    Existing registrations may be dictionaries containing "student_id" and
    "course_id", or two-item tuples/lists such as ("S001", "CS101").
    """
    if not isinstance(student_id, str) or not student_id.strip():
        return {"success": False, "message": "Invalid input: student ID is required."}

    if not isinstance(course_id, str) or not course_id.strip():
        return {"success": False, "message": "Invalid input: course ID is required."}

    student_id = student_id.strip()
    course_id = course_id.strip()

    if (
        not isinstance(capacity, int)
        or isinstance(capacity, bool)
        or capacity < 0
    ):
        return {"success": False, "message": "Invalid input: capacity must be zero or greater."}

    if (
        not isinstance(current_enrolment, int)
        or isinstance(current_enrolment, bool)
        or current_enrolment < 0
    ):
        return {
            "success": False,
            "message": "Invalid input: current enrolment must be zero or greater.",
        }

    if not isinstance(existing_registrations, (list, tuple)):
        return {
            "success": False,
            "message": "Invalid input: existing registrations must be a list or tuple.",
        }

    for registration in existing_registrations:
        if isinstance(registration, dict):
            registered_student = registration.get("student_id")
            registered_course = registration.get("course_id")
        elif isinstance(registration, (list, tuple)) and len(registration) == 2:
            registered_student, registered_course = registration
        else:
            continue

        if (
            isinstance(registered_student, str)
            and isinstance(registered_course, str)
            and registered_student.strip() == student_id
            and registered_course.strip() == course_id
        ):
            return {
                "success": False,
                "message": "Duplicate registration rejected.",
            }

    if current_enrolment >= capacity:
        return {
            "success": False,
            "message": "Registration rejected: the course is full.",
        }

    return {
        "success": True,
        "message": "Registration accepted.",
        "student_id": student_id,
        "course_id": course_id,
    }


if __name__ == "__main__":
    tests = [
        ("New student", "S001", "CS101", 30, 20, []),
        ("Duplicate", "S001", "CS101", 30, 20, [("S001", "CS101")]),
        ("Full course", "S002", "CS101", 30, 30, []),
        ("Empty student ID", "", "CS101", 30, 20, []),
        ("Empty course ID", "S001", "", 30, 20, []),
    ]

    for label, student_id, course_id, capacity, enrolment, registrations in tests:
        result = register_course(
            student_id,
            course_id,
            capacity,
            enrolment,
            registrations,
        )
        print(f"{label}: {result['message']} (success={result['success']})")
