from django.db import migrations, models
import django.db.models.deletion


class Migration(migrations.Migration):
    initial = True

    dependencies = []

    operations = [
        migrations.CreateModel(
            name="Student",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("phone", models.CharField(max_length=20)),
                ("image", models.ImageField(blank=True, null=True, upload_to="students/")),
                ("age", models.PositiveIntegerField()),
                ("gender", models.CharField(choices=[("male", "Male"), ("female", "Female")], max_length=10)),
                ("address", models.CharField(max_length=255)),
                ("level", models.CharField(choices=[("L1", "L1"), ("L2", "L2"), ("L3", "L3"), ("L4", "L4"), ("L5", "L5"), ("L6", "L6")], max_length=2)),
            ],
        ),
        migrations.CreateModel(
            name="Teacher",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("name", models.CharField(max_length=100)),
                ("age", models.PositiveIntegerField()),
                ("salary", models.DecimalField(decimal_places=2, max_digits=10)),
            ],
        ),
        migrations.CreateModel(
            name="Course",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("name", models.CharField(max_length=100)),
                ("hours", models.PositiveIntegerField()),
                ("level", models.CharField(choices=[("L1", "L1"), ("L2", "L2"), ("L3", "L3"), ("L4", "L4"), ("L5", "L5"), ("L6", "L6")], max_length=2)),
                ("teacher", models.ForeignKey(blank=True, null=True, on_delete=django.db.models.deletion.SET_NULL, related_name="courses", to="school.teacher")),
            ],
        ),
        migrations.CreateModel(
            name="StudentCourse",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("grade", models.DecimalField(decimal_places=2, max_digits=5)),
                ("course", models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name="student_courses", to="school.course")),
                ("student", models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name="student_courses", to="school.student")),
            ],
            options={
                "constraints": [models.UniqueConstraint(fields=("student", "course"), name="unique_student_course")],
            },
        ),
    ]
