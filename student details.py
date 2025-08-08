### Define the Student class
##class Student:
##   
##    def __init__(self, roll_no, name, marks):
##        self.roll_no = roll_no  
##        self.name = name        
##        self.marks = marks  
##
##
##students = []
##
### Function to add a new student
##
##def add_student():
##    roll_no = int(input("Enter roll number: "))  
##    name = input("Enter name: ")                  
##    marks = float(input("Enter marks: "))         
##    student = Student(roll_no, name, marks)       
##    students.append(student)                      
##    print(f"Student {name} added successfully!")
##
### Function to display all students
##
##def display_students():
##    if not students:
##        print("No student records found.")
##        return
##    for student in students:
##        print(f"Roll No: {student.roll_no}, Name: {student.name}, Marks: {student.marks}")
##
### Function to update a student's details
##
##def update_student():
##    roll_no = int(input("Enter the roll number of the student to update: "))
##    for student in students:
##        if student.roll_no == roll_no:
##            student.name = input("Enter new name: ")
##            student.marks = float(input("Enter new marks: "))
##            print("Student details updated!")
##            break
##    else:
##        print("Student not found!")
##
### Function to delete a student's record
##
##def delete_student():
##    roll_no = int(input("Enter the roll number of the student to delete: "))
##    for index, student in enumerate(students):
##        if student.roll_no == roll_no:
##            del students[index]
##            print(f"Student with roll number {roll_no} deleted!")
##            break
##    else:
##        print("Student not found!")
##
### Main function to drive the program
##
##def main():
##    while True:
##        choice = input("""
##        1. Add student
##        2. Display students
##        3. Update student
##        4. Delete student
##        5. Exit
##        Enter your choice: """)
##        
##        if choice == '1':
##            add_student()
##        elif choice == '2':
##            display_students()
##        elif choice == '3':
##            update_student()
##        elif choice == '4':
##            delete_student()
##        elif choice == '5':
##            break
##        else:
##            print("Invalid choice. Please try again.")
##
##### Entry point of the program
####if __name__ == "__main__":
####    main()





##
##students = []
##
### Function to add a new student
##
##def add_student():
##    roll_no = input("Enter roll number: ")
##    name = input("Enter name: ")
##    marks = float(input("Enter marks: "))
##    student = {'roll_no': roll_no, 'name': name, 'marks': marks}
##    students.append(student)
##    print(f"Student {name} added successfully!")
##
### Function to display all students
##def display_students():
##    if not students:
##        print("No student records found.")
##        return
##    print("\nStudent Records:")
##    for student in students:
##        print(f"Roll No: {student['roll_no']}, Name: {student['name']}, Marks: {student['marks']}")
##
### Function to search for a student by roll number
##def search_student():
##    roll_no = input("Enter roll number to search: ")
##    for student in students:
##        if student['roll_no'] == roll_no:
##            print(f"Student found: Roll No: {student['roll_no']}, Name: {student['name']}, Marks: {student['marks']}")
##            return
##    print("Student not found.")
##
### Function to delete a student by roll number
##def delete_student():
##    roll_no = input("Enter roll number to delete: ")
##    for student in students:
##        if student['roll_no'] == roll_no:
##            students.remove(student)
##            print(f"Student with roll number {roll_no} deleted successfully!")
##            return
##    print("Student not found.")
##
### Main function to drive the program
##def main():
##    while True:
##        print("\nStudent Management System")
##        print("1. Add student")
##        print("2. Display students")
##        print("3. Search student")
##        print("4. Delete student")
##        print("5. Exit")
##        choice = input("Enter your choice: ")
##
##        if choice == '1':
##            add_student()
##        elif choice == '2':
##            display_students()
##        elif choice == '3':
##            search_student()
##        elif choice == '4':
##            delete_student()
##        elif choice == '5':
##            break
##        else:
##            print("Invalid choice. Please try again.")
##
### Entry point of the program
##if __name__ == "__main__":
##    main()





##
##import csv
##
### Define the file to store student records
##student_file = 'students.csv'
##
### Function to add a new student
##def add_student():
##    roll_no = input("Enter roll number: ")
##    name = input("Enter name: ")
##    age = input("Enter age: ")
##    email = input("Enter email: ")
##    phone = input("Enter phone number: ")
##    student_data = [roll_no, name, age, email, phone]
##    with open(student_file, mode='a', newline='') as file:
##        writer = csv.writer(file)
##        writer.writerow(student_data)
##    print("Student added successfully!")
##
### Function to display all students
##def display_students():
##    try:
##        with open(student_file, mode='r') as file:
##            reader = csv.reader(file)
##            print("\nStudent Records:")
##            print("Roll No | Name | Age | Email | Phone")
##            print("-" * 50)
##            for row in reader:
##                print(" | ".join(row))
##    except FileNotFoundError:
##        print("No student records found.")
##
### Function to search for students
##def search_students():
##    search_term = input("Enter roll number, name, or email to search: ").lower()
##    found = False
##    try:
##        with open(student_file, mode='r') as file:
##            reader = csv.reader(file)
##            print("\nSearch Results:")
##            print("Roll No | Name | Age | Email | Phone")
##            print("-" * 50)
##            for row in reader:
##                if any(search_term in field.lower() for field in row):
##                    print(" | ".join(row))
##                    found = True
##        if not found:
##            print("No matching records found.")
##    except FileNotFoundError:
##        print("No student records found.")
##
### Function to delete a student
##def delete_student():
##    roll_no = input("Enter roll number of the student to delete: ")
##    students = []
##    deleted = False
##    try:
##        with open(student_file, mode='r') as file:
##            reader = csv.reader(file)
##            for row in reader:
##                if row[0] != roll_no:
##                    students.append(row)
##                else:
##                    deleted = True
##        if deleted:
##            with open(student_file, mode='w', newline='') as file:
##                writer = csv.writer(file)
##                writer.writerows(students)
##            print(f"Student with roll number {roll_no} deleted successfully!")
##        else:
##            print("Student not found.")
##    except FileNotFoundError:
##        print("No student records found.")
##
### Main function to run the program
##def main():
##    while True:
##        print("\nStudent Management System")
##        print("1. Add Student")
##        print("2. Display Students")
##        print("3. Search Students")
##        print("4. Delete Student")
##        print("5. Exit")
##        choice = input("Enter your choice: ")
##
##        if choice == '1':
##            add_student()
##        elif choice == '2':
##            display_students()
##        elif choice == '3':
##            search_students()
##        elif choice == '4':
##            delete_student()
##        elif choice == '5':
##            break
##        else:
##            print("Invalid choice. Please try again.")
##
##if __name__ == "__main__":
##    main()
##





##
##
### Initialize an empty list to store student records
##students = []
##
### Function to add a new student record
##def add_student():
##    roll_no = input("Enter roll number: ")
##    name = input("Enter name: ")
##    age = input("Enter age: ")
##    email = input("Enter email: ")
##    student = {
##        'roll_no': roll_no,
##        'name': name,
##        'age': age,
##        'email': email
##    }
##    students.append(student)
##    print(f"Student {name} added successfully!")
##
### Function to display all student records
##def display_students():
##    if not students:
##        print("No student records found.")
##        return
##    print("\nStudent Records:")
##    print("Roll No | Name | Age | Email")
##    print("-" * 50)
##    for student in students:
##        print(f"{student['roll_no']} | {student['name']} | {student['age']} | {student['email']}")
##
### Function to search for a student by roll number
##def search_student():
##    roll_no = input("Enter roll number to search: ")
##    for student in students:
##        if student['roll_no'] == roll_no:
##            print(f"Student found: Roll No: {student['roll_no']}, Name: {student['name']}, Age: {student['age']}, Email: {student['email']}")
##            return
##    print("Student not found.")
##
### Function to delete a student record by roll number
##def delete_student():
##    roll_no = input("Enter roll number to delete: ")
##    for student in students:
##        if student['roll_no'] == roll_no:
##            students.remove(student)
##            print(f"Student with roll number {roll_no} deleted successfully!")
##            return
##    print("Student not found.")
##
### Main function to drive the program
##def main():
##    while True:
##        # Display the menu
##        print("\nStudent Record System")
##        print("1. Add Student")
##        print("2. Display Students")
##        print("3. Search Student")
##        print("4. Delete Student")
##        print("5. Exit")
##        choice = input("Enter your choice: ")
##
##        if choice == '1':
##            add_student()
##        elif choice == '2':
##            display_students()
##        elif choice == '3':
##            search_student()
##        elif choice == '4':
##            delete_student()
##        elif choice == '5':
##            break
##        else:
##            print("Invalid choice. Please try again.")
##
### Entry point of the program
##if __name__ == "__main__":
##    main()
##



















