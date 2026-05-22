from django.core.exceptions import ValidationError
from django.db import models


LEVEL_CHOICES = [
    ("L1", "L1"),
    ("L2", "L2"),
    ("L3", "L3"),
    ("L4", "L4"),
    ("L5", "L5"),
    ("L6", "L6"),
]


class Teacher(models.Model):
    name = models.CharField(max_length=100)
    age = models.PositiveIntegerField()
    salary = models.DecimalField(max_digits=10, decimal_places=2)

    def __str__(self):
        return self.name


class Course(models.Model):
    name = models.CharField(max_length=100)
    hours = models.PositiveIntegerField()
    level = models.CharField(max_length=2, choices=LEVEL_CHOICES)
    teacher = models.ForeignKey(
        Teacher,
        on_delete=models.SET_NULL,
        related_name="courses",
        blank=True,
        null=True,
    )

    def __str__(self):
        return f"{self.name} ({self.level})"


class Student(models.Model):
    GENDER_CHOICES = [
        ("male", "Male"),
        ("female", "Female"),
    ]

    phone = models.CharField(max_length=20)
    image = models.ImageField(upload_to="students/", blank=True, null=True)
    age = models.PositiveIntegerField()
    gender = models.CharField(max_length=10, choices=GENDER_CHOICES)
    address = models.CharField(max_length=255)
    level = models.CharField(max_length=2, choices=LEVEL_CHOICES)

    def __str__(self):
        return f"Student {self.id} - {self.level}"


class StudentCourse(models.Model):
    student = models.ForeignKey(
        Student,
        on_delete=models.CASCADE,
        related_name="student_courses",
    )
    course = models.ForeignKey(
        Course,
        on_delete=models.CASCADE,
        related_name="student_courses",
    )
    grade = models.DecimalField(max_digits=5, decimal_places=2)

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=["student", "course"],
                name="unique_student_course",
            )
        ]

    def clean(self):
        if not self.student_id or not self.course_id:
            return

        if self.student.level != self.course.level:
            raise ValidationError("Student level must be equal to course level.")

        if self.course.teacher_id is None:
            raise ValidationError("Course must have a teacher before student can take it.")

    def save(self, *args, **kwargs):
        self.full_clean()
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.student} - {self.course} - {self.grade}"
