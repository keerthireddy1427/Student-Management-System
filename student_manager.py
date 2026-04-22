import json
import os

FILE = "students.json"

# Load data
def load_data():
    if not os.path.exists(FILE):
        return []
    with open(FILE, "r") as f:
        return json.load(f)

# Save data
def save_data(data):
    with open(FILE, "w") as f:
        json.dump(data, f, indent=4)

# Add student
def add_student():
    name = input("Enter name: ")
    marks = input("Enter marks: ")
    data = load_data()
    data.append({"name": name, "marks": marks})
    save_data(data)
    print("Student added successfully!")

# View students
def view_students():
    data = load_data()
    if not data:
        print("No records found.")
        return
    for i, student in enumerate(data):
        print(f"{i+1}. {student['name']} - {student['marks']}")

# Update student
def update_student():
    data = load_data()
    view_students()
    index = int(input("Enter student number to update: ")) - 1
    if 0 <= index < len(data):
        data[index]["name"] = input("New name: ")
        data[index]["marks"] = input("New marks: ")
        save_data(data)
        print("Updated successfully!")
    else:
        print("Invalid selection.")

# Delete student
def delete_student():
    data = load_data()
    view_students()
    index = int(input("Enter student number to delete: ")) - 1
    if 0 <= index < len(data):
        data.pop(index)
        save_data(data)
        print("Deleted successfully!")
    else:
        print("Invalid selection.")

# Main menu
while True:
    print("\n--- Student Management System ---")
    print("1. Add Student")
    print("2. View Students")
    print("3. Update Student")
    print("4. Delete Student")
    print("5. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        add_student()
    elif choice == "2":
        view_students()
    elif choice == "3":
        update_student()
    elif choice == "4":
        delete_student()
    elif choice == "5":
        break
    else:
        print("Invalid choice")