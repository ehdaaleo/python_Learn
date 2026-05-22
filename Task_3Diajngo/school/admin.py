from django.contrib import admin

from .models import Course, Student, StudentCourse, Teacher


@admin.register(Teacher)
class TeacherAdmin(admin.ModelAdmin):
    list_display = ["id", "name", "age", "salary"]
    search_fields = ["name"]
    list_filter = ["age", "salary"]


@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):
    list_display = ["id", "name", "hours", "level", "teacher"]
    search_fields = ["name", "teacher__name"]
    list_filter = ["level", "hours", "teacher"]


@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ["id", "phone", "age", "gender", "address", "level"]
    search_fields = ["phone", "address"]
    list_filter = ["level", "gender", "age"]


@admin.register(StudentCourse)
class StudentCourseAdmin(admin.ModelAdmin):
    list_display = ["id", "student", "course", "grade"]
    list_filter = ["course", "grade"]
