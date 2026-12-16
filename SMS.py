class Student:
    def __init__(self):
        self.id = None
        self.name = None
        self.gender = None
        self.age = None
        self.course = None
        self.classroom = None
        self.contact = None

    def addStudent(self):
        print("----------[ Add Student ]----------")
        self.id = int(input("ID : "))
        self.name = input("Name : ")
        self.gender = input("Gender : ")
        self.age = int(input("Age : "))
        self.course = input("Course : ")
        self.classroom = input("Classroom : ")
        self.contact = input("Contact : ")
        print("-----------------------------------")

    def header():
        print(f"{'ID':<5}{'Name':<15}{'Gender':<8}{"Age":<5}{'Course':<15}{'Classroom':<15}{'Contact':<15}")
    def listAllStudent(self):
        print(f"{self.id:<5}{self.name:<15}{self.gender:<8}{self.age:<5}{self.course:<15}{self.classroom:<15}{self.contact:<15}")

def menu():
    print("----------[ Student System Management ]----------")
    print("[1]. Add Student")
    print("[2]. Display All Student")
    print("[3]. Exit")
    print("-------------------------------------------------")

students = []
while(True):
    menu()
    choice = int(input("Enter your choice : "))
    match(choice):
        case 1:
            student = Student()
            student.addStudent()
            students.append(student)
        case 2:
            if len(students) == 0:
                print("No student yet!")
            else:
                print("----------[ List All Student ]----------")
                Student.header()
                for student in students:
                    student.listAllStudent()
                print("----------------------------------------")
        case 3:
            print("Thank you for your visiting. See you!")
            break
        case _:
            print("Invalid choice. Please try again!")

