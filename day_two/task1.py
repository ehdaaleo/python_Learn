from pathlib import Path


def get_file_paths():
    base_path = Path(__file__).parent
    students_path = base_path / "students.txt"
    grades_path = base_path / "grades.txt"
    return students_path, grades_path


def write_students(students_path, students):
    with open(students_path, "w") as file:
        for student_id, name in students:
            file.write(f"{student_id},{name}\n")


def write_grades(grades_path, grades):
    with open(grades_path, "w") as file:
        for student_id, subject, grade in grades:
            file.write(f"{student_id},{subject},{grade}\n")


def print_student_names(students_path):
    print("All student names:")
    with open(students_path, "r") as file:
        for line in file:
            student_id, name = line.strip().split(",")
            print(name)


def print_python_grades(grades_path):
    print("\nPython grades:")
    with open(grades_path, "r") as file:
        for line in file:
            student_id, subject, grade = line.strip().split(",")
            if subject == "Python":
                print(f"Student ID: {student_id} - Grade: {grade}")


def load_students(students_path):
    students_data = {}
    with open(students_path, "r") as file:
        for line in file:
            student_id, name = line.strip().split(",")
            students_data[student_id] = name
    return students_data


def load_grades(grades_path):
    grades_data = {}
    with open(grades_path, "r") as file:
        for line in file:
            student_id, subject, grade = line.strip().split(",")
            if student_id not in grades_data:
                grades_data[student_id] = []
            grades_data[student_id].append((subject, int(grade)))
    return grades_data


def find_student(students_data, grades_data):
    student_id = input("\nEnter student ID: ")

    if student_id in students_data:
        print("Student name:", students_data[student_id])
        print("Grades:")
        for subject, grade in grades_data.get(student_id, []):
            print(f"{subject}: {grade}")
    else:
        print("Student not found.")


def calculate_averages(students_data, grades_data):
    print("\nAverage grade for each student:")
    for student_id, student_grades in grades_data.items():
        total = sum(grade for subject, grade in student_grades)
        average = total / len(student_grades)
        print(f"{students_data[student_id]}: {average}")


def main():
    students_path, grades_path = get_file_paths()

    students = [
        ("1", "Ahmed Ali"),
        ("2", "Sara Mohamed"),
        ("3", "Omar Hassan"),
    ]

    grades = [
        ("1", "Python", 85),
        ("1", "Math", 90),
        ("2", "Python", 78),
        ("2", "English", 88),
        ("3", "Python", 92),
        ("3", "Math", 80),
    ]

    write_students(students_path, students)
    write_grades(grades_path, grades)

    print_student_names(students_path)
    print_python_grades(grades_path)

    students_data = load_students(students_path)
    grades_data = load_grades(grades_path)

    find_student(students_data, grades_data)
    calculate_averages(students_data, grades_data)


if __name__ == "__main__":
    main()