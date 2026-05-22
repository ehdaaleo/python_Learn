from django.core.exceptions import ValidationError as DjangoValidationError
from rest_framework import serializers

from .models import Course, Student, StudentCourse, Teacher


class TeacherSerializer(serializers.ModelSerializer):
    class Meta:
        model = Teacher
        fields = ["id", "name", "age", "salary"]


class CourseSerializer(serializers.ModelSerializer):
    teacher_name = serializers.CharField(source="teacher.name", read_only=True)

    class Meta:
        model = Course
        fields = ["id", "name", "hours", "level", "teacher", "teacher_name"]


class StudentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Student
        fields = ["id", "phone", "image", "age", "gender", "address", "level"]


class StudentCourseSerializer(serializers.ModelSerializer):
    student_level = serializers.CharField(source="student.level", read_only=True)
    course_level = serializers.CharField(source="course.level", read_only=True)
    course_name = serializers.CharField(source="course.name", read_only=True)

    class Meta:
        model = StudentCourse
        fields = [
            "id",
            "student",
            "course",
            "grade",
            "student_level",
            "course_level",
            "course_name",
        ]

    def validate(self, attrs):
        instance = self.instance or StudentCourse()
        for field in ["student", "course", "grade"]:
            if field in attrs:
                setattr(instance, field, attrs[field])

        try:
            instance.clean()
        except DjangoValidationError as exc:
            raise serializers.ValidationError(exc.messages)
        return attrs
