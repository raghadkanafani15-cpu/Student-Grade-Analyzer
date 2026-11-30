import json


class Course:
    def __init__(self, course_name, course_code, credits):
        self.course_name = course_name
        self.course_code = course_code
        self.credits = credits

    def display_course(self):
        print("Course name:", self.course_name)
        print("Course code:", self.course_code)
        print("Credits:", self.credits)


class Student:
    def __init__(self, name, student_id):
        self.name = name
        self.student_id = student_id
        self.courses = []
        self.grades = {}

    def display_info(self):
        print("Name:", self.name)
        print("ID:", self.student_id)
        print("Courses:")
        if len(self.courses) == 0:
            print("No courses yet")
        else:
            for course in self.courses:
                print(course.course_code, "-", course.course_name)

    def enroll_course(self, available_courses):
        if len(available_courses) == 0:
            print("There are no courses available.")
            return

        print("Available courses:")
        number = 1
        for course in available_courses:
            print(number, "-", course.course_name, "-", course.course_code)
            number = number + 1

        choice = input("Choose a course number: ")
        while not choice.isdigit():
            print("Invalid choice. Enter a number.")
            choice = input("Choose a course number: ")

        choice = int(choice)
        if choice < 1 or choice > len(available_courses):
            print("Invalid choice.")
            return

        course = available_courses[choice - 1]

        for enrolled_course in self.courses:
            if enrolled_course.course_code == course.course_code:
                print(self.name, "is already enrolled in", course.course_name)
                return

        self.courses.append(course)
        print(self.name, "was enrolled in", course.course_name)


class StudentManager:
    def __init__(self):
        self.students = []

    def add_student(self, student):
        for s in self.students:
            if s.student_id == student.student_id:
                print("Student ID already exists")
                return False

        self.students.append(student)
        print("Student added successfully")
        return True

    def find_student(self, student_id):
        for s in self.students:
            if s.student_id == student_id:
                return s
        return None

    def remove_student(self, student_id):
        student = self.find_student(student_id)

        if student is None:
            print("Student not found")
            return False

        self.students.remove(student)
        print("Student removed successfully")
        return True

    def display_students(self):
        if len(self.students) == 0:
            print("No students registered")
        else:
            for s in self.students:
                s.display_info()
                print("--------------------")


class GradeManager:
    def __init__(self):
        self.grades = {}

        self.weights = {
            "Quizzes": 0.30,
            "Project": 0.25,
            "Final": 0.40,
            "Homework": 0.05
        }

        self.assessments = ["Quizzes", "Project", "Final", "Homework"]

    def add_grade(self, student_id, course_code, assessment, grade):
        if assessment not in self.assessments:
            print("Invalid assessment")
            return False

        if not isinstance(grade, (int, float)):
            print("Grade must be a number")
            return False

        if grade < 0 or grade > 100:
            print("Grade must be between 0 and 100")
            return False

        key = (student_id, course_code)

        if key not in self.grades:
            self.grades[key] = {}

        if assessment in self.grades[key]:
            print("Grade already exists")
            return False

        self.grades[key][assessment] = grade
        print("Grade added successfully")
        return True

    def update_grade(self, student_id, course_code, assessment, grade):
        if assessment not in self.assessments:
            print("Invalid assessment")
            return False

        key = (student_id, course_code)

        if key not in self.grades:
            print("Grades not found")
            return False

        if assessment not in self.grades[key]:
            print("Assessment not found")
            return False

        if not isinstance(grade, (int, float)):
            print("Grade must be a number")
            return False

        if grade < 0 or grade > 100:
            print("Grade must be between 0 and 100")
            return False

        self.grades[key][assessment] = grade
        print("Grade updated successfully")
        return True

    def calculate_average(self, student_id, course_code):
        key = (student_id, course_code)

        if key not in self.grades:
            return None

        for assessment in self.assessments:
            if assessment not in self.grades[key]:
                return None

        average = 0
        for assessment in self.assessments:
            average = average + self.grades[key][assessment] * self.weights[assessment]

        return average

    def get_highest_grade(self, student_id, course_code):
        key = (student_id, course_code)

        if key not in self.grades:
            return None

        highest = None
        for assessment in self.grades[key]:
            grade = self.grades[key][assessment]
            if highest is None or grade > highest:
                highest = grade

        return highest

    def get_lowest_grade(self, student_id, course_code):
        key = (student_id, course_code)

        if key not in self.grades:
            return None

        lowest = None
        for assessment in self.grades[key]:
            grade = self.grades[key][assessment]
            if lowest is None or grade < lowest:
                lowest = grade

        return lowest


class ReportManager:
    def __init__(self, grade_manager):
        self.grade_manager = grade_manager

    def generate_student_report(self, student):
        print("\n----- STUDENT REPORT -----")
        print("Name:", student.name)
        print("Student ID:", student.student_id)

        if len(student.courses) == 0:
            print("No courses enrolled.")
            return

        total = 0
        count = 0

        print("\nCourses and Grades:")

        for course in student.courses:
            print("Course:", course.course_name)
            average = self.grade_manager.calculate_average(student.student_id, course.course_code)

            if average is None:
                print("Weighted Grade: Not available")
            else:
                print("Weighted Grade:", round(average, 2))
                total = total + average
                count = count + 1

        if count > 0:
            average = total / count
            print("\nAverage Grade:", round(average, 2))

            if average >= 90:
                print("Performance: Excellent")
            elif average >= 80:
                print("Performance: Very Good")
            elif average >= 70:
                print("Performance: Good")
            elif average >= 60:
                print("Performance: Pass")
            else:
                print("Performance: Failed")
        else:
            print("\nNo complete grades available.")

    def calculate_average(self, student):
        total = 0
        count = 0

        for course in student.courses:
            average = self.grade_manager.calculate_average(student.student_id, course.course_code)
            if average is not None:
                total = total + average
                count = count + 1

        if count == 0:
            return 0

        return total / count

    def analyze_performance(self, student):
        average = self.calculate_average(student)

        print("\n----- PERFORMANCE ANALYSIS -----")

        if average == 0:
            print("No grades available for analysis.")
        else:
            print("Student:", student.name)
            print("Average:", round(average, 2))

            if average >= 90:
                print("Excellent performance!")
            elif average >= 80:
                print("Very good performance!")
            elif average >= 70:
                print("Good performance!")
            elif average >= 60:
                print("Average performance.")
            else:
                print("Needs improvement.")

    def generate_class_report(self, students):
        print("\n----- CLASS REPORT -----")

        if len(students) == 0:
            print("No students registered")
            return

        for student in students:
            average = self.calculate_average(student)
            print(student.name, "(" + student.student_id + "):",
                  "No grades available" if average == 0 else round(average, 2))


class FileManager:
    def save_data(self, filename, student_manager, course_list, grade_manager):
        data = {
            "courses": [],
            "students": [],
            "grades": {}
        }

        for course in course_list:
            data["courses"].append({
                "course_name": course.course_name,
                "course_code": course.course_code,
                "credits": course.credits
            })

        for student in student_manager.students:
            course_codes = []
            for course in student.courses:
                course_codes.append(course.course_code)

            data["students"].append({
                "name": student.name,
                "student_id": student.student_id,
                "courses": course_codes
            })

        for key in grade_manager.grades:
            student_id = key[0]
            course_code = key[1]
            grade_key = student_id + "|" + course_code
            data["grades"][grade_key] = grade_manager.grades[key]

        try:
            with open(filename, "w") as file:
                json.dump(data, file, indent=4)
            print("Data saved successfully")
            return True
        except OSError:
            print("Error: Could not save data")
            return False

    def load_data(self, filename, student_manager, course_list, grade_manager):
        try:
            with open(filename, "r") as file:
                data = json.load(file)
        except FileNotFoundError:
            print("Saved data file not found")
            return False
        except json.JSONDecodeError:
            print("Error: Saved data is not valid JSON")
            return False
        except OSError:
            print("Error: Could not load data")
            return False

        course_list.clear()
        student_manager.students.clear()
        grade_manager.grades.clear()

        for course_data in data.get("courses", []):
            course = Course(course_data["course_name"],
                            course_data["course_code"],
                            course_data["credits"])
            course_list.append(course)

        for student_data in data.get("students", []):
            student = Student(student_data["name"], student_data["student_id"])

            for course_code in student_data.get("courses", []):
                for course in course_list:
                    if course.course_code == course_code:
                        student.courses.append(course)
                        break

            student_manager.students.append(student)

        for grade_key in data.get("grades", {}):
            parts = grade_key.split("|", 1)
            if len(parts) == 2:
                student_id = parts[0]
                course_code = parts[1]
                grade_manager.grades[(student_id, course_code)] = data["grades"][grade_key]

        print("Data loaded successfully")
        return True


def read_number(prompt):
    while True:
        value = input(prompt)
        try:
            number = float(value)
            return number
        except ValueError:
            print("Invalid number. Try again.")


def read_integer(prompt):
    while True:
        value = input(prompt)
        try:
            number = int(value)
            return number
        except ValueError:
            print("Invalid number. Try again.")


def find_course(course_list, course_code):
    for course in course_list:
        if course.course_code.lower() == course_code.lower():
            return course
    return None


def main():
    student_manager = StudentManager()
    grade_manager = GradeManager()
    report_manager = ReportManager(grade_manager)
    file_manager = FileManager()
    course_list = []

    while True:
        print("\n===== STUDENT GRADE ANALYZER =====")
        print("1. Add student")
        print("2. Remove student")
        print("3. Search student")
        print("4. Display all students")
        print("5. Add course")
        print("6. Display courses")
        print("7. Enroll student in a course")
        print("8. Add grade")
        print("9. Update grade")
        print("10. Calculate weighted average")
        print("11. Highest and lowest grades")
        print("12. Student report")
        print("13. Class report")
        print("14. Analyze student performance")
        print("15. Save data")
        print("16. Load data")
        print("17. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            name = input("Student name: ").strip()
            student_id = input("Student ID: ").strip()

            if name == "" or student_id == "":
                print("Name and ID cannot be empty")
            elif student_manager.find_student(student_id) is not None:
                print("Student ID already exists")
            else:
                student_manager.add_student(Student(name, student_id))

        elif choice == "2":
            student_id = input("Student ID to remove: ").strip()
            student_manager.remove_student(student_id)

        elif choice == "3":
            student_id = input("Student ID to search: ").strip()
            student = student_manager.find_student(student_id)
            if student is None:
                print("Student not found")
            else:
                student.display_info()

        elif choice == "4":
            student_manager.display_students()

        elif choice == "5":
            course_name = input("Course name: ").strip()
            course_code = input("Course code: ").strip()
            credits = read_integer("Credits: ")

            if course_name == "" or course_code == "":
                print("Course name and code cannot be empty")
            elif credits < 1:
                print("Credits must be at least 1")
            elif find_course(course_list, course_code) is not None:
                print("Course code already exists")
            else:
                course_list.append(Course(course_name, course_code, credits))
                print("Course added successfully")

        elif choice == "6":
            if len(course_list) == 0:
                print("No courses available")
            else:
                for course in course_list:
                    course.display_course()
                    print("--------------------")

        elif choice == "7":
            student_id = input("Student ID: ").strip()
            student = student_manager.find_student(student_id)
            if student is None:
                print("Student not found")
            else:
                student.enroll_course(course_list)

        elif choice == "8" or choice == "9":
            student_id = input("Student ID: ").strip()
            student = student_manager.find_student(student_id)

            if student is None:
                print("Student not found")
            else:
                course_code = input("Course code: ").strip()
                course = find_course(course_list, course_code)

                if course is None:
                    print("Course not found")
                else:
                    enrolled = False
                    for enrolled_course in student.courses:
                        if enrolled_course.course_code.lower() == course.course_code.lower():
                            enrolled = True
                            break

                    if not enrolled:
                        print("Student is not enrolled in this course")
                    else:
                        print("Assessments:")
                        for assessment in grade_manager.assessments:
                            print("-", assessment)

                        assessment = input("Assessment: ").strip()
                        grade = read_number("Grade (0-100): ")

                        if choice == "8":
                            grade_manager.add_grade(student_id, course.course_code,
                                                    assessment, grade)
                        else:
                            grade_manager.update_grade(student_id, course.course_code,
                                                       assessment, grade)

        elif choice == "10":
            student_id = input("Student ID: ").strip()
            student = student_manager.find_student(student_id)

            if student is None:
                print("Student not found")
            else:
                course_code = input("Course code: ").strip()
                average = grade_manager.calculate_average(student_id, course_code)

                if average is None:
                    print("Complete grades are not available for this course")
                else:
                    print("Weighted average:", round(average, 2))

        elif choice == "11":
            student_id = input("Student ID: ").strip()
            course_code = input("Course code: ").strip()

            highest = grade_manager.get_highest_grade(student_id, course_code)
            lowest = grade_manager.get_lowest_grade(student_id, course_code)

            if highest is None:
                print("No grades available")
            else:
                print("Highest grade:", highest)
                print("Lowest grade:", lowest)

        elif choice == "12":
            student_id = input("Student ID: ").strip()
            student = student_manager.find_student(student_id)

            if student is None:
                print("Student not found")
            else:
                report_manager.generate_student_report(student)

        elif choice == "13":
            report_manager.generate_class_report(student_manager.students)

        elif choice == "14":
            student_id = input("Student ID: ").strip()
            student = student_manager.find_student(student_id)

            if student is None:
                print("Student not found")
            else:
                report_manager.analyze_performance(student)

        elif choice == "15":
            filename = input("Filename (for example data.json): ").strip()
            if filename == "":
                filename = "data.json"
            file_manager.save_data(filename, student_manager, course_list, grade_manager)

        elif choice == "16":
            filename = input("Filename (for example data.json): ").strip()
            if filename == "":
                filename = "data.json"
            file_manager.load_data(filename, student_manager, course_list, grade_manager)

        elif choice == "17":
            print("Goodbye!")
            break

        else:
            print("Invalid option. Try again.")


if __name__ == "__main__":
    main()
