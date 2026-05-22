import django

from .models import Course, Student, StudentCourse, Teacher


class StudentForm(django.forms.ModelForm):
    class Meta:
        model = Student
        fields = ["phone", "image", "age", "gender", "address", "level"]


class TeacherForm(django.forms.ModelForm):
    class Meta:
        model = Teacher
        fields = ["name", "age", "salary"]


class CourseForm(django.forms.ModelForm):
    class Meta:
        model = Course
        fields = ["name", "hours", "level", "teacher"]


class AssignTeacherForm(django.forms.ModelForm):
    class Meta:
        model = Course
        fields = ["teacher"]


class AddCourseToStudentForm(django.forms.ModelForm):
    class Meta:
        model = StudentCourse
        fields = ["course", "grade"]

    def __init__(self, *args, **kwargs):
        self.student = kwargs.pop("student")
        super().__init__(*args, **kwargs)

    def clean(self):
        cleaned_data = super().clean()
        course = cleaned_data.get("course")

        if course:
            if self.student.level != course.level:
                raise django.forms.ValidationError("This student cannot take this course because levels are different.")

            if course.teacher is None:
                raise django.forms.ValidationError("This student cannot take this course because the course has no teacher.")

            if StudentCourse.objects.filter(student=self.student, course=course).exists():
                raise django.forms.ValidationError("This student already has this course.")

        return cleaned_data
