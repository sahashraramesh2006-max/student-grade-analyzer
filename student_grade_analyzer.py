
# Student Grade Analyzer Using Python

# Function to calculate grade
def calculate_grade(average):
    if average >= 90:
        return "A+"
    elif average >= 80:
        return "A"
    elif average >= 70:
        return "B"
    elif average >= 60:
        return "C"
    elif average >= 50:
        return "D"
    else:
        return "F"


# Function to analyze student marks
def analyze_student():

    print("===== STUDENT GRADE ANALYZER =====")

    name = input("Enter Student Name: ")

    subjects = ["Python", "Java", "C++", "Maths", "English"]

    marks = []

    # Get marks from user
    for subject in subjects:
        while True:
            try:
                mark = float(input("Enter marks in " + subject + ": "))

                if 0 <= mark <= 100:
                    marks.append(mark)
                    break
                else:
                    print("Enter marks between 0 and 100.")

            except ValueError:
                print("Please enter a valid number.")

    # Calculate total and average
    total = sum(marks)
    average = total / len(subjects)

    # Calculate grade
    grade = calculate_grade(average)

    # Check pass or fail
    if all(mark >= 35 for mark in marks):
        status = "PASS"
    else:
        status = "FAIL"

    # Store student details in dictionary
    student = {
        "Name": name,
        "Marks": marks,
        "Total": total,
        "Average": average,
        "Grade": grade,
        "Status": status
    }

    # Display student report
    print("\n===== STUDENT PERFORMANCE REPORT =====")
    print("Student Name:", student["Name"])

    for i in range(len(subjects)):
        print(subjects[i], ":", student["Marks"][i])

    print("Total Marks:", student["Total"], "/ 500")
    print("Average:", round(student["Average"], 2), "%")
    print("Grade:", student["Grade"])
    print("Result:", student["Status"])

    print("======================================")


# Run the application
analyze_student()
