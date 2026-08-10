from datetime import date

students = {
    1: "Chaitanya Khanke",
    2: "Swapnil Kamthe",
    3: "Taran Gajjalwar",
    4: "Adarsh Chandragade",
    5: "Aashish Marwade",
    6: "Darshan Satone",
    7: "Shreyas Umare"
}

attendance = {}

def show_students():
    print("\nStudent List")
    for roll, name in students.items():
        print(f"{roll}. {name}")

def mark_attendance():
    today = str(date.today())

    if today in attendance:
        print("\nAttendance already marked for today.")
        return

    attendance[today] = {}
    print(f"\nAttendance - {today}")

    for roll, name in students.items():
        while True:
            status = input(f"{name} (P/A): ").strip().upper()

            if status == "P":
                attendance[today][roll] = "Present"
                break
            elif status == "A":
                attendance[today][roll] = "Absent"
                break
            else:
                print("Invalid input. Please enter P or A.")

    print("\nAttendance saved successfully.")

def view_attendance():
    if not attendance:
        print("\nNo attendance records found.")
        return

    day = input("\nEnter date (YYYY-MM-DD) or press Enter for today: ").strip()

    if not day:
        day = str(date.today())

    if day not in attendance:
        print("No attendance found for this date.")
        return

    print(f"\nAttendance Report - {day}")

    for roll, status in attendance[day].items():
        print(f"{students[roll]} - {status}")

def student_history():
    try:
        roll = int(input("\nEnter Roll Number: "))
    except ValueError:
        print("Please enter a valid roll number.")
        return

    if roll not in students:
        print("Student not found.")
        return

    present = 0
    total = 0
    print(f"\nAttendance History - {students[roll]}")

    for day, records in attendance.items():
        if roll in records:
            status = records[roll]
            print(f"{day} - {status}")
            total += 1
            if status == "Present":
                present += 1

    if total == 0:
        print("No attendance records found.")
        return

    percentage = (present / total) * 100
    print(f"\nAttendance Percentage: {percentage:.2f}%")

def menu():
    while True:
        print("\n=== Student Attendance Management System ===")
        print("1. Show Students")
        print("2. Mark Attendance")
        print("3. View Attendance by Date")
        print("4. Student History")
        print("5. Exit")

        choice = input("Enter choice: ").strip()

        if choice == "1":
            show_students()
        elif choice == "2":
            mark_attendance()
        elif choice == "3":
            view_attendance()
        elif choice == "4":
            student_history()
        elif choice == "5":
            print("\nThank you!")
            break
        else:
            print("Invalid choice. Try again.")

if __name__ == "__main__":
    menu()
