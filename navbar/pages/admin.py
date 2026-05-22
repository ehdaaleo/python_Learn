from django.contrib import admin

from .models import Course, Student, StudentCourse, Teacher


@admin.register(Teacher)
class TeacherAdmin(admin.ModelAdmin):
    list_display = ("id", "name", "age", "salary")
    search_fields = ("name",)
    list_filter = ("age",)


@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):
    list_display = ("id", "name", "hours", "level", "teacher")
    search_fields = ("name", "teacher__name")
    list_filter = ("level", "teacher")


@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ("id", "phone", "age", "gender", "level", "address")
    search_fields = ("phone", "address")
    list_filter = ("gender", "level", "age")


@admin.register(StudentCourse)
class StudentCourseAdmin(admin.ModelAdmin):
    list_display = ("id", "student", "course", "grade")
    search_fields = ("student__phone", "course__name")
    list_filter = ("course__level", "course__teacher")
