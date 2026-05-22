from django.contrib import messages
from django.shortcuts import get_object_or_404, redirect, render

from .forms import AddCourseToStudentForm, AssignTeacherForm, CourseForm, StudentForm, TeacherForm
from .models import Course, Student, StudentCourse, Teacher


def home(request):
    return render(request, "pages/home.html")


def about(request):
    return render(request, "pages/about.html")


def contact(request):
    return render(request, "pages/contact.html")


def students(request):
    students_list = Student.objects.all().order_by("id")

    student_id = request.GET.get("id")
    phone = request.GET.get("phone")
    age = request.GET.get("age")
    gender = request.GET.get("gender")
    address = request.GET.get("address")
    level = request.GET.get("level")

    if student_id:
        students_list = students_list.filter(id=student_id)
    if phone:
        students_list = students_list.filter(phone__icontains=phone)
    if age:
        students_list = students_list.filter(age=age)
    if gender:
        students_list = students_list.filter(gender=gender)
    if address:
        students_list = students_list.filter(address__icontains=address)
    if level:
        students_list = students_list.filter(level=level)

    return render(request, "pages/students.html", {"students": students_list})


def add_student(request):
    form = StudentForm(request.POST or None, request.FILES or None)

    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, "Student added successfully.")
        return redirect("students")

    return render(request, "pages/form.html", {"form": form, "title": "Add student"})


def edit_student(request, student_id):
    student = get_object_or_404(Student, id=student_id)
    form = StudentForm(request.POST or None, request.FILES or None, instance=student)

    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, "Student updated successfully.")
        return redirect("student_detail", student_id=student.id)

    return render(request, "pages/form.html", {"form": form, "title": "Edit student"})


def delete_student(request, student_id):
    student = get_object_or_404(Student, id=student_id)

    if request.method == "POST":
        student.delete()
        messages.success(request, "Student deleted successfully.")
        return redirect("students")

    return render(
        request,
        "pages/confirm_delete.html",
        {"object": student, "title": "Delete student", "cancel_url": "students"},
    )


def student_detail(request, student_id):
    student = get_object_or_404(Student, id=student_id)
    form = AddCourseToStudentForm(request.POST or None, student=student)

    if request.method == "POST" and form.is_valid():
        student_course = form.save(commit=False)
        student_course.student = student
        student_course.save()
        messages.success(request, "Course added to student.")
        return redirect("student_detail", student_id=student.id)

    return render(request, "pages/student_detail.html", {"student": student, "form": form})


def remove_student_course(request, student_id, student_course_id):
    student = get_object_or_404(Student, id=student_id)
    student_course = get_object_or_404(StudentCourse, id=student_course_id, student=student)

    if request.method == "POST":
        student_course.delete()
        messages.success(request, "Course removed from student.")
        return redirect("student_detail", student_id=student.id)

    return render(
        request,
        "pages/confirm_delete.html",
        {
            "object": student_course,
            "title": "Remove course from student",
            "cancel_url": "student_detail",
            "cancel_id": student.id,
        },
    )


def teachers(request):
    teachers_list = Teacher.objects.all().order_by("id")

    teacher_id = request.GET.get("id")
    name = request.GET.get("name")
    age = request.GET.get("age")
    salary = request.GET.get("salary")

    if teacher_id:
        teachers_list = teachers_list.filter(id=teacher_id)
    if name:
        teachers_list = teachers_list.filter(name__icontains=name)
    if age:
        teachers_list = teachers_list.filter(age=age)
    if salary:
        teachers_list = teachers_list.filter(salary=salary)

    return render(request, "pages/teachers.html", {"teachers": teachers_list})


def add_teacher(request):
    form = TeacherForm(request.POST or None)

    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, "Teacher added successfully.")
        return redirect("teachers")

    return render(request, "pages/form.html", {"form": form, "title": "Add teacher"})


def edit_teacher(request, teacher_id):
    teacher = get_object_or_404(Teacher, id=teacher_id)
    form = TeacherForm(request.POST or None, instance=teacher)

    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, "Teacher updated successfully.")
        return redirect("teachers")

    return render(request, "pages/form.html", {"form": form, "title": "Edit teacher"})


def delete_teacher(request, teacher_id):
    teacher = get_object_or_404(Teacher, id=teacher_id)

    if request.method == "POST":
        teacher.delete()
        messages.success(request, "Teacher deleted successfully.")
        return redirect("teachers")

    return render(
        request,
        "pages/confirm_delete.html",
        {"object": teacher, "title": "Delete teacher", "cancel_url": "teachers"},
    )


def courses(request):
    courses_list = Course.objects.select_related("teacher").all().order_by("id")

    course_id = request.GET.get("id")
    name = request.GET.get("name")
    hours = request.GET.get("hours")
    level = request.GET.get("level")
    teacher = request.GET.get("teacher")

    if course_id:
        courses_list = courses_list.filter(id=course_id)
    if name:
        courses_list = courses_list.filter(name__icontains=name)
    if hours:
        courses_list = courses_list.filter(hours=hours)
    if level:
        courses_list = courses_list.filter(level=level)
    if teacher:
        courses_list = courses_list.filter(teacher__name__icontains=teacher)

    return render(request, "pages/courses.html", {"courses": courses_list})


def add_course(request):
    form = CourseForm(request.POST or None)

    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, "Course added successfully.")
        return redirect("courses")

    return render(request, "pages/form.html", {"form": form, "title": "Add course"})


def edit_course(request, course_id):
    course = get_object_or_404(Course, id=course_id)
    form = CourseForm(request.POST or None, instance=course)

    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, "Course updated successfully.")
        return redirect("courses")

    return render(request, "pages/form.html", {"form": form, "title": "Edit course"})


def delete_course(request, course_id):
    course = get_object_or_404(Course, id=course_id)

    if request.method == "POST":
        course.delete()
        messages.success(request, "Course deleted successfully.")
        return redirect("courses")

    return render(
        request,
        "pages/confirm_delete.html",
        {"object": course, "title": "Delete course", "cancel_url": "courses"},
    )


def assign_teacher(request, course_id):
    course = get_object_or_404(Course, id=course_id)
    form = AssignTeacherForm(request.POST or None, instance=course)

    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, "Teacher assigned to course.")
        return redirect("courses")

    return render(request, "pages/form.html", {"form": form, "title": f"Assign teacher to {course.name}"})
