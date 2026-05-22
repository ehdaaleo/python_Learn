from django.core.exceptions import ValidationError
from django.test import TestCase

from .models import Course, Student, StudentCourse, Teacher


class PagesTests(TestCase):
    def test_main_pages_open(self):
        urls = ["/", "/students/", "/courses/", "/teachers/"]

        for url in urls:
            response = self.client.get(url)
            self.assertEqual(response.status_code, 200)


class CrudTests(TestCase):
    def setUp(self):
        self.teacher = Teacher.objects.create(name="Ahmed", age=40, salary=10000)
        self.course = Course.objects.create(name="Python", hours=3, level="L1", teacher=self.teacher)
        self.student = Student.objects.create(
            phone="01000000000",
            age=20,
            gender="Male",
            address="Cairo",
            level="L1",
        )

    def test_student_crud_pages(self):
        create_response = self.client.post(
            "/students/add/",
            {
                "phone": "01111111111",
                "age": 21,
                "gender": "Female",
                "address": "Giza",
                "level": "L2",
            },
        )
        self.assertEqual(create_response.status_code, 302)

        edit_response = self.client.post(
            f"/students/{self.student.id}/edit/",
            {
                "phone": "01222222222",
                "age": 22,
                "gender": "Male",
                "address": "Alex",
                "level": "L1",
            },
        )
        self.assertEqual(edit_response.status_code, 302)

        self.student.refresh_from_db()
        self.assertEqual(self.student.phone, "01222222222")

        delete_response = self.client.post(f"/students/{self.student.id}/delete/")
        self.assertEqual(delete_response.status_code, 302)
        self.assertFalse(Student.objects.filter(id=self.student.id).exists())

    def test_teacher_crud_pages(self):
        create_response = self.client.post(
            "/teachers/add/",
            {"name": "Mona", "age": 35, "salary": 12000},
        )
        self.assertEqual(create_response.status_code, 302)

        edit_response = self.client.post(
            f"/teachers/{self.teacher.id}/edit/",
            {"name": "Ahmed Ali", "age": 41, "salary": 11000},
        )
        self.assertEqual(edit_response.status_code, 302)

        self.teacher.refresh_from_db()
        self.assertEqual(self.teacher.name, "Ahmed Ali")

        delete_response = self.client.post(f"/teachers/{self.teacher.id}/delete/")
        self.assertEqual(delete_response.status_code, 302)
        self.assertFalse(Teacher.objects.filter(id=self.teacher.id).exists())

    def test_course_crud_pages(self):
        create_response = self.client.post(
            "/courses/add/",
            {"name": "Database", "hours": 4, "level": "L1", "teacher": self.teacher.id},
        )
        self.assertEqual(create_response.status_code, 302)

        edit_response = self.client.post(
            f"/courses/{self.course.id}/edit/",
            {"name": "Advanced Python", "hours": 5, "level": "L1", "teacher": self.teacher.id},
        )
        self.assertEqual(edit_response.status_code, 302)

        self.course.refresh_from_db()
        self.assertEqual(self.course.name, "Advanced Python")

        delete_response = self.client.post(f"/courses/{self.course.id}/delete/")
        self.assertEqual(delete_response.status_code, 302)
        self.assertFalse(Course.objects.filter(id=self.course.id).exists())

    def test_remove_course_from_student(self):
        student_course = StudentCourse.objects.create(
            student=self.student,
            course=self.course,
            grade=90,
        )

        response = self.client.post(f"/students/{self.student.id}/courses/{student_course.id}/remove/")

        self.assertEqual(response.status_code, 302)
        self.assertFalse(StudentCourse.objects.filter(id=student_course.id).exists())


class StudentCourseRulesTests(TestCase):
    def setUp(self):
        self.teacher = Teacher.objects.create(name="Ahmed", age=40, salary=10000)
        self.student = Student.objects.create(
            phone="01000000000",
            age=20,
            gender="Male",
            address="Cairo",
            level="L1",
        )

    def test_student_can_take_course_with_same_level_and_teacher(self):
        course = Course.objects.create(name="Python", hours=3, level="L1", teacher=self.teacher)

        student_course = StudentCourse.objects.create(
            student=self.student,
            course=course,
            grade=95,
        )

        self.assertEqual(student_course.grade, 95)

    def test_student_cannot_take_course_with_different_level(self):
        course = Course.objects.create(name="Django", hours=3, level="L2", teacher=self.teacher)

        with self.assertRaises(ValidationError):
            StudentCourse.objects.create(student=self.student, course=course, grade=80)

    def test_student_cannot_take_course_without_teacher(self):
        course = Course.objects.create(name="Database", hours=3, level="L1")

        with self.assertRaises(ValidationError):
            StudentCourse.objects.create(student=self.student, course=course, grade=80)
