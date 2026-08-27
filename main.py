class StudentProfile:
    platform = "KodNest"
    total_students = 0

    def __init__(self, student_id, name, branch, score ):
        self.student_id = student_id
        self.name = name
        self.branch = branch
        self.__score = score
        StudentProfile.total_students += 1

    @property
    def getScore(self):
        return self.__score

    @getScore.setter
    def setScore(self, value):
        if 0 <= value <= 100:
            self.__score = value
        else:
            print("Invalid score. Score must be between 0 and 100.")
    
    @staticmethod
    def is_valid_score(score):
        return True if 0 <= score <= 100 else False

    @staticmethod
    def normalize_name(name):
        normalized_name = name.strip().title()
        return normalized_name

    def get_placement_status(self):
        if self.__score >= 80:
            placement_status = "Placement Ready"
        elif 60 <= self.__score <= 79:
            placement_status = "Need More Practice"
        else:
            placement_status = "Not Ready"

    def display_profile(self):
        print(f"Student ID: {self.student_id}")
        print(f"Name: {self.name}")
        print(f"Branch: {self.branch}")
        print(f"Mock Score: {self.__score}")
        print(f"Placement Status: {self.get_placement_status()}")
        print(f"Platform: {StudentProfile.platform}")

    @classmethod
    def from_string(cls, info_string):
        student_id, name, branch, score = info_string.split(",")
        return cls(student_id, name, branch, int(score))

    @classmethod
    def change_platform(new_platform):
        StudentProfile.platform = new_platform
        
    @classmethod
    def show_total_students():
        print(f"Total students: {StudentProfile.total_students}")


students = []

while True:
    print(f"===== Student Placement Tracker =====\n"
    f"1. Add Student\n"
    f"2. Display All Students\n"
    f"3. Update Student Score\n"
    f"4. Change Platform\n"
    f"5. Show Total Students\n"
    f"6. Exit\n")

    choice = int(input("Enter your choice: "))
    
    if choice == 1:
        student_id = int(input("Enter student ID: "))
        if student_id in students:
            print("Student with this ID already exists.")
        else:
            name = input("Enter student name: ")
            branch = input("Enter student branch: ")
            score = int(input("Enter student score: "))
            students.append(StudentProfile(student_id, name, branch, score))
            print("Student added successfully.")
    elif choice == 2:
        for student in students:
            student.display_profile()
            if len(students) == 0:
                print("No students found.")
                break
    elif choice == 3:
        student_id = int(input("Enter student ID: "))
        for student in students:
            if student.student_id == student_id:
                score = int(input("Enter new score: "))
                student.setScore(score)
                print("Student score updated successfully.")
                print(f"Updated Score: {student.getScore}")
                print(f"Updated Status: {student.get_placement_status()}")
            else:
                print("Student not found.")
                break
    elif choice == 4:
        new_platform = input("Enter new platform: ")
        StudentProfile.change_platform(new_platform)
        print("Platform changed successfully.")
    elif choice == 5:
        print(f"Total students: {StudentProfile.total_students}")
    elif choice == 6:
        print("Thank you for using the Student Placement Tracker.")
        break
    else:
        print("Invalid choice. Please try again.")

    
