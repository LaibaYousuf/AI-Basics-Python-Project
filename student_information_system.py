# Function to display student information
def display_students(student_list):
    print("\n----- Student Records -----")
    for student in student_list:
        print("Name:", student[0])
        print("Age:", student[1])
        print("Grade:", student[2])
        print("--------------------------")


# List to store student records
students = []

# Take number of students
num = int(input("Enter the number of students: "))

# Loop to take input
for i in range(num):
    print("\nEnter details of Student", i + 1)

    name = input("Enter Name: ")
    age = int(input("Enter Age: "))
    grade = int(input("Enter Grade (Marks): "))

    # Store information in a list
    students.append([name, age, grade])

# Use if/else condition
print("\nResult Status:")
for student in students:
    if student[2] >= 50:
        print(student[0], "has Passed.")
    else:
        print(student[0], "has Failed.")

# Call the function
display_students(students)