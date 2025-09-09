#write a code in user can perform following these function by typing number

##1. Add student
##2. Display student
##3. search srudent
##4. update student
##5. Delete student
##6. sort record
##7. Delete



records = []   


# 1. Add Student
def add_student():
    name = input("Enter name: ")
    roll = int(input("Enter roll no: "))
    subject = input("Enter subject: ")
    marks = int(input("Enter marks: "))

    student = {"name": name, "roll": roll, "subject": subject, "marks": marks}
    records.append(student)
    print("✅ Student record added successfully!")

# 2. Display Students
def display_students():
    if records:
        for student in records:
            print("====================")
            print(f"Name   : {student['name']}")
            print(f"Roll   : {student['roll']}")
            print(f"Subject: {student['subject']}")
            print(f"Marks  : {student['marks']}")
    else:
        print("❌ No records found!")

# 3. Search Student
def search_student():
    roll = int(input("Enter roll no to search: "))
    for idx, student in enumerate(records):
        if student["roll"] == roll:
            return student, idx
    print("❌ Record not found!")
    return None, None

# 4. Update Student
def update_student():
    student, idx = search_student()
    if student:
        print("✅ Record Found")
        print(f"Name: {student['name']}, Current Marks: {student['marks']}")
        new_marks = int(input("Enter new marks: "))
        records[idx]["marks"] = new_marks
        print("✅ Marks updated successfully!")
    else:
        print("❌ Update failed.")

# 5. Delete Student
def delete_student():
    student, idx = search_student()
    if student:
        records.pop(idx)
        print("✅ Record deleted successfully!")
    else:
        print("❌ Delete failed.")

# 6. Sort Records
def sort_records():
    if records:
        records.sort(key=lambda x: x["marks"], reverse=True)
        print("✅ Records sorted by marks (descending).")
    else:
        print("❌ Empty records! Unable to sort.")


while True:
    print("\n=================")
    print("1. Add student")
    print("2. Display students")
    print("3. Search student")
    print("4. Update student")
    print("5. Delete student")
    print("6. Sort records")
    print("7. Exit")

    choice = input("Enter your choice: ")

    if choice == '1':
        add_student()
    elif choice == '2':
        display_students()
    elif choice == '3':
        search_student()
    elif choice == '4':
        update_student()
    elif choice == '5':
        delete_student()
    elif choice == '6':
        sort_records()
    elif choice == '7':
        print("🚪 Exiting program...")
        break
    else:
        print("❌ Invalid choice! Please try again.")

