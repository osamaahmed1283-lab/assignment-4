#write a code in user can perform following these function by typing number

##1. Add student
##2. Display student
##3. search srudent
##4. update student
##5. Delete student
##6. sort record
##7. Delete

records = []

# 1. Add student
def add_student():
    name = input("Enter name: ")
    roll_num = int(input("Enter roll no: "))  # int lena behtar hai
    course = input("Enter course: ")
    marks = int(input("Enter marks: "))

    records.append([name, roll_num, course, marks])
    print("✅ Record successfully added...")

# 2. Display students
def display_student():
    if records:
        for record in records:
            print("====================")
            print(f"Name: {record[0]}")
            print(f"Roll no: {record[1]}")
            print(f"Course: {record[2]}")
            print(f"Marks: {record[3]}")
    else:
        print("❌ No records found!")

# 3. Search student
def search_student():
    try:
        roll = int(input("Enter Roll Number to Search: "))
        for idx, s in enumerate(records):
            if s[1] == roll:
                return s, idx
        print("❌ Record Not Found")
        return None, None
    except ValueError:
        print("❌ Please enter a valid number for Roll Number!")
        return None, None

# 4. Update student
def update_student():
    found, idx = search_student()
    if found is not None:
        print("✅ Record Found")
        print("-----------------")
        print(f"Name: {found[0]}")
        print(f"Roll no: {found[1]}")
        print(f"Course: {found[2]}")
        print(f"Marks: {found[3]}")
        print("-----------------")

        update_marks = int(input("Enter marks to update: "))
        records[idx][3] = update_marks
        print("✅ Marks updated successfully!")
    else:
        print("❌ Student not found in the list!! Unable to update.")

# 5. Delete student
def delete_student():
    found, idx = search_student()
    if found is not None:
        records.pop(idx)
        print("✅ Record deleted successfully!")
    else:
        print("❌ Student not found!! Unable to delete.")

# 6. Sort records
def sort_records():
    if records:
        records.sort(key=lambda x: x[3], reverse=True)
        print("✅ Records sorted by marks (descending).")
    else:
        print("❌ Empty records!! Unable to sort.")


# ===== MAIN MENU =====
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
        display_student()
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
