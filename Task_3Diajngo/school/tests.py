from django.urls import reverse
from rest_framework import status
from rest_framework.test import APITestCase

from .models import Course, Student, StudentCourse, Teacher


class SchoolApiTests(APITestCase):
    def setUp(self):
        self.teacher = Teacher.objects.create(name="Ahmed", age=35, salary=12000)
        self.student = Student.objects.create(
            phone="01000000000",
            age=20,
            gender="male",
            address="Cairo",
            level="L1",
        )
        self.course = Course.objects.create(
            name="Python",
            hours=40,
            level="L1",
            teacher=self.teacher,
        )

    def test_student_can_take_course_with_same_level_and_teacher(self):
        response = self.client.post(
            reverse("studentcourse-list"),
            {"student": self.student.id, "course": self.course.id, "grade": "95.00"},
            format="json",
        )

        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(StudentCourse.objects.count(), 1)

    def test_student_cannot_take_course_with_different_level(self):
        course = Course.objects.create(
            name="Advanced Django",
            hours=30,
            level="L2",
            teacher=self.teacher,
        )

        response = self.client.post(
            reverse("studentcourse-list"),
            {"student": self.student.id, "course": course.id, "grade": "80.00"},
            format="json",
        )

        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn("Student level must be equal to course level.", str(response.data))

    def test_student_cannot_take_course_without_teacher(self):
        course = Course.objects.create(name="Networks", hours=20, level="L1")

        response = self.client.post(
            reverse("studentcourse-list"),
            {"student": self.student.id, "course": course.id, "grade": "70.00"},
            format="json",
        )

        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn("Course must have a teacher before student can take it.", str(response.data))

    def test_assign_teacher_to_course_action(self):
        course = Course.objects.create(name="Databases", hours=25, level="L1")

        response = self.client.post(
            reverse("course-assign-teacher", kwargs={"pk": course.id}),
            {"teacher": self.teacher.id},
            format="json",
        )

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        course.refresh_from_db()
        self.assertEqual(course.teacher, self.teacher)

    def test_filter_by_any_model_field(self):
        response = self.client.get(reverse("course-list"), {"level": "L1", "hours": "40"})

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 1)
        self.assertEqual(response.data[0]["name"], "Python")
