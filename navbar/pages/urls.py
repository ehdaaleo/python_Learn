from django.urls import path

from . import views


urlpatterns = [
    path("", views.home, name="home"),
    path("about/", views.about, name="about"),
    path("contact/", views.contact, name="contact"),
    path("students/", views.students, name="students"),
    path("students/add/", views.add_student, name="add_student"),
    path("students/<int:student_id>/", views.student_detail, name="student_detail"),
    path("students/<int:student_id>/edit/", views.edit_student, name="edit_student"),
    path("students/<int:student_id>/delete/", views.delete_student, name="delete_student"),
    path(
        "students/<int:student_id>/courses/<int:student_course_id>/remove/",
        views.remove_student_course,
        name="remove_student_course",
    ),
    path("teachers/", views.teachers, name="teachers"),
    path("teachers/add/", views.add_teacher, name="add_teacher"),
    path("teachers/<int:teacher_id>/edit/", views.edit_teacher, name="edit_teacher"),
    path("teachers/<int:teacher_id>/delete/", views.delete_teacher, name="delete_teacher"),
    path("courses/", views.courses, name="courses"),
    path("courses/add/", views.add_course, name="add_course"),
    path("courses/<int:course_id>/edit/", views.edit_course, name="edit_course"),
    path("courses/<int:course_id>/delete/", views.delete_course, name="delete_course"),
    path("courses/<int:course_id>/assign-teacher/", views.assign_teacher, name="assign_teacher"),
]
