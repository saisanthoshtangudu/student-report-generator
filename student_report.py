def write_student_report(name, marks_dict):
    total = sum(marks_dict.values())
    average = total / len(marks_dict)

    if average >= 90:
        grade = "A+"
    elif average >= 80:
        grade = "A"
    elif average >= 70:
        grade = "B"
    elif average >= 50:
        grade = "C"
    else:
        grade = "F"

    with open(f"{name}_report.txt", "w") as f:
        f.write("=" * 30 + "\n")
        f.write("STUDENT REPORT\n")
        f.write("=" * 30 + "\n")
        f.write(f"Name    : {name}\n")
        f.write("-" * 30 + "\n")

        for subject, mark in marks_dict.items():
            f.write(f"{subject:10} : {mark}\n")

        f.write("-" * 30 + "\n")
        f.write(f"Total   : {total}\n")
        f.write(f"Average : {average:.2f}\n")
        f.write(f"Grade   : {grade}\n")
        f.write("=" * 30 + "\n")

    print(f"{name}'s report saved ✅")

#Take a input from user
name = input("Enter Student Name : ")

maths = int(input("Enter Maths Marks : "))
science = int(input("Enter Science Marks : "))
english = int(input("Enter English Marks : "))

marks = { "Maths": maths, "Science": science, "English": english}

# Write report
write_student_report(name,marks)


# Read and display
with open(f"{name}_report.txt", "r") as f:
    print(f.read())

