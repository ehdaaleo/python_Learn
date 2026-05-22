from rest_framework import status, viewsets
from rest_framework.decorators import action
from rest_framework.response import Response

from .models import Course, Student, StudentCourse, Teacher
from .serializers import (
    CourseSerializer,
    StudentCourseSerializer,
    StudentSerializer,
    TeacherSerializer,
)


class TeacherViewSet(viewsets.ModelViewSet):
    queryset = Teacher.objects.all().order_by("id")
    serializer_class = TeacherSerializer


class CourseViewSet(viewsets.ModelViewSet):
    queryset = Course.objects.select_related("teacher").order_by("id")
    serializer_class = CourseSerializer

    @action(detail=True, methods=["post"], url_path="assign-teacher")
    def assign_teacher(self, request, pk=None):
        course = self.get_object()
        teacher_id = request.data.get("teacher")

        if not teacher_id:
            return Response(
                {"teacher": ["This field is required."]},
                status=status.HTTP_400_BAD_REQUEST,
            )

        try:
            teacher = Teacher.objects.get(pk=teacher_id)
        except Teacher.DoesNotExist:
            return Response(
                {"teacher": ["Teacher not found."]},
                status=status.HTTP_404_NOT_FOUND,
            )

        course.teacher = teacher
        course.save(update_fields=["teacher"])
        return Response(self.get_serializer(course).data)


class StudentViewSet(viewsets.ModelViewSet):
    queryset = Student.objects.all().order_by("id")
    serializer_class = StudentSerializer


class StudentCourseViewSet(viewsets.ModelViewSet):
    queryset = StudentCourse.objects.select_related("student", "course", "course__teacher").order_by("id")
    serializer_class = StudentCourseSerializer
