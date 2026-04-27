import json

FILE_NAME = "students.json"


def load_data():
    try:
        with open(FILE_NAME, "r") as file:
            return json.load(file)
    except FileNotFoundError:
        return {}



def save_data(students):
    with open(FILE_NAME, "w") as file:
        json.dump(students, file)


def add_student(students):
    name = input("Enter student name: ")
    score = int(input("Enter student score: "))

    students[name] = score
    print("Student added successfully!")


def view_students(students):
    if not students:
        print("No student records found.")
        return

    print("\n--- Student Records ---")
    for name, score in students.items():
        print(f"{name}: {score}")

def update_student(students):
    name = input("Enter student name to update: ")

    if name in students:
        new_score = int(input("Enter new score: "))
        students[name] = new_score
        print("Score updated successfully!")
    else:
        print("Student not found.")


def delete_student(students):
    name = input("Enter student name to delete: ")

    if name in students:
        del students[name]
        print("Student deleted successfully!")
    else:
        print("Student not found.")


def show_statistics(students):
    if not students:
        print("No data available.")
        return

    scores = students.values()

    average = sum(scores) / len(scores)
    highest = max(scores)
    lowest = min(scores)

    print("\n--- Statistics ---")
    print("Average Score:", average)
    print("Highest Score:", highest)
    print("Lowest Score:", lowest)


def main():
    students = load_data()

    while True:
        print("\n===== STUDENT SCORE TRACKER =====")
        print("1. Add student")
        print("2. View students")
        print("3. Update student")
        print("4. Delete student")
        print("5. Show statistics")
        print("6. Save & Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            add_student(students)

        elif choice == "2":
            view_students(students)

        elif choice == "3":
            update_student(students)

        elif choice == "4":
            delete_student(students)

        elif choice == "5":
            show_statistics(students)

        elif choice == "6":
            save_data(students)
            print("Data saved. Exiting program...")
            break

        else:
            print("Invalid option. Try again.")

