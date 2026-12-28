"""A small, menu-driven student management system."""


students = {}


def get_marks():
    """Ask for marks until the user enters a number from 0 to 100."""
    while True:
        try:
            marks = float(input("Enter marks (0-100): "))
        except ValueError:
            print("Please enter a number.")
            continue

        if 0 <= marks <= 100:
            return marks

        print("Marks must be between 0 and 100.")


def add_student():
    """Read a student's details and add them to the records."""
    name = input("Enter student name: ").strip()
    if not name:
        print("Name cannot be empty.")
        return

    roll_number = input("Enter roll number: ").strip()
    if not roll_number:
        print("Roll number cannot be empty.")
        return
    if roll_number in students:
        print("A student with that roll number already exists.")
        return

    marks = get_marks()
    students[roll_number] = {"name": name, "marks": marks}
    print("Student added successfully.")


def display_students():
    """Print every student record."""
    if not students:
        print("There are no student records yet.")
        return

    print("\nStudent records")
    print("-" * 40)
    for roll_number, student in students.items():
        print(
            f"Roll number: {roll_number} | "
            f"Name: {student['name']} | Marks: {student['marks']:g}"
        )


def search_student():
    """Find and print one student using their roll number."""
    roll_number = input("Enter the roll number to search: ").strip()
    student = students.get(roll_number)

    if student is None:
        print("Student not found.")
        return

    print(
        f"Roll number: {roll_number} | "
        f"Name: {student['name']} | Marks: {student['marks']:g}"
    )


def update_student():
    """Change a student's name and/or marks."""
    roll_number = input("Enter the roll number to update: ").strip()
    student = students.get(roll_number)

    if student is None:
        print("Student not found.")
        return

    new_name = input(
        f"Enter new name, or press Enter to keep {student['name']}: "
    ).strip()
    if new_name:
        student["name"] = new_name

    while True:
        new_marks = input(
            f"Enter new marks, or press Enter to keep {student['marks']:g}: "
        ).strip()
        if not new_marks:
            break

        try:
            marks = float(new_marks)
        except ValueError:
            print("Please enter a number or press Enter to keep the current marks.")
            continue

        if 0 <= marks <= 100:
            student["marks"] = marks
            break

        print("Marks must be between 0 and 100.")

    print("Student information updated.")


def delete_student():
    """Remove a student record using its roll number."""
    roll_number = input("Enter the roll number to delete: ").strip()

    if roll_number not in students:
        print("Student not found.")
        return

    del students[roll_number]
    print("Student record deleted.")


def main():
    """Show the menu repeatedly until the user chooses to exit."""
    while True:
        print("\nStudent Management System")
        print("1. Add student")
        print("2. Display all students")
        print("3. Search for a student")
        print("4. Update student information")
        print("5. Delete student")
        print("6. Exit")

        choice = input("Choose an option (1-6): ").strip()

        if choice == "1":
            add_student()
        elif choice == "2":
            display_students()
        elif choice == "3":
            search_student()
        elif choice == "4":
            update_student()
        elif choice == "5":
            delete_student()
        elif choice == "6":
            print("Goodbye!")
            break
        else:
            print("Please choose a number from 1 to 6.")


if __name__ == "__main__":
    main()
