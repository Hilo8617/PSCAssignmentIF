# Student Equipment Booking System

# Classes

class Student:
    def __init__(self, first_name, last_name):
        self.first_name = first_name
        self.last_name = last_name

    def full_name(self):
        return self.first_name + " " + self.last_name


class Equipment:
    def __init__(self, name):
        self.name = name


class Booking:
    def __init__(self, student, equipment, start_date, end_date):
        self.student = student
        self.equipment = equipment
        self.start_date = start_date
        self.end_date = end_date


# Data Storage

students = [
    Student("Ilia", "Domini"),
    Student("Alina", "Taylor"),
    Student("Matvey", "Pukan"),
    Student("Vladi", "Mirput"),
    Student("Leo", "Marodonna"),
    Student("Ronaldo", "Messi")
]

equipment_list = [
    Equipment("LaptopWin1"),
    Equipment("LaptopMac1"),
    Equipment("LaptopWin2"),
    Equipment("LaptopMac2"),
    Equipment("LaptopWin3"),
    Equipment("LaptopMac3"),
    Equipment("Tablet1"),
    Equipment("Tablet2")
]

bookings = []


# Date Validation

def is_leap_year(year):
    if year % 400 == 0:
        return True
    elif year % 100 == 0:
        return False
    elif year % 4 == 0:
        return True
    else:
        return False


def is_valid_date(date_text):
    if len(date_text) != 10:
        return False
    if date_text[4] != "-" or date_text[7] != "-":
        return False

    year_text = date_text[0:4]
    month_text = date_text[5:7]
    day_text = date_text[8:10]

    if not year_text.isdigit() or not month_text.isdigit() or not day_text.isdigit():
        return False

    year  = int(year_text)
    month = int(month_text)
    day   = int(day_text)

    if year < 2025 or year > 2030:
        return False
    if month < 1 or month > 12:
        return False

    days_in_month = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
    if is_leap_year(year):
        days_in_month[1] = 29

    if day < 1 or day > days_in_month[month - 1]:
        return False

    return True


# Student Functions

def find_student(first_name, last_name):
    for student in students:
        if student.first_name.lower() == first_name.lower() and \
           student.last_name.lower() == last_name.lower():
            return student
    return None


def add_student():
    print("\nAdd Student")
    first_name = input("Enter first name: ").strip()
    last_name  = input("Enter last name: ").strip()

    if first_name == "" or last_name == "":
        print("First name and last name cannot be empty.")
        return

    if find_student(first_name, last_name) is not None:
        print("A student with this name already exists.")
        return

    new_student = Student(first_name, last_name)
    students.append(new_student)
    print("Student added: " + new_student.full_name())


def remove_student():
    print("\nRemove Student")

    if len(students) == 0:
        print("No students in the system.")
        return

    first_name = input("Enter first name: ").strip()
    last_name  = input("Enter last name: ").strip()

    student = find_student(first_name, last_name)

    if student is None:
        print("Student not found.")
        return

    # Remove all bookings for this student
    removed_bookings = 0
    i = 0
    while i < len(bookings):
        if bookings[i].student == student:
            bookings.pop(i)
            removed_bookings += 1
        else:
            i += 1

    students.remove(student)
    print("Student removed: " + first_name + " " + last_name)
    if removed_bookings > 0:
        print("(" + str(removed_bookings) + " booking(s) also removed.)")


def view_students():
    print("\nStudent List")
    if len(students) == 0:
        print("No students in the system.")
        return
    count = 1
    for student in students:
        print(str(count) + ". " + student.full_name())
        count += 1


# Equipment Functions

def find_equipment(name):
    for item in equipment_list:
        if item.name.lower() == name.lower():
            return item
    return None


def add_equipment():
    print("\nAdd Equipment")
    name = input("Enter equipment name: ").strip()

    if name == "":
        print("Equipment name cannot be empty.")
        return

    if find_equipment(name) is not None:
        print("This equipment already exists.")
        return

    new_equipment = Equipment(name)
    equipment_list.append(new_equipment)
    print("Equipment added: " + name)


def remove_equipment():
    print("\nRemove Equipment")

    if len(equipment_list) == 0:
        print("No equipment in the system.")
        return

    name = input("Enter equipment name to remove: ").strip()
    item = find_equipment(name)

    if item is None:
        print("Equipment not found.")
        return

    # Remove all bookings for this equipment
    removed_bookings = 0
    i = 0
    while i < len(bookings):
        if bookings[i].equipment == item:
            bookings.pop(i)
            removed_bookings += 1
        else:
            i += 1

    equipment_list.remove(item)
    print("Equipment removed: " + name)
    if removed_bookings > 0:
        print("(" + str(removed_bookings) + " booking(s) also removed.)")


def view_equipment():
    print("\nEquipment List")
    if len(equipment_list) == 0:
        print("No equipment in the system.")
        return
    count = 1
    for item in equipment_list:
        print(str(count) + ". " + item.name)
        count += 1


# Booking Functions

def is_equipment_booked_on_dates(equipment, start_date, end_date):
    for booking in bookings:
        if booking.equipment == equipment:
            if start_date <= booking.end_date and end_date >= booking.start_date:
                return booking
    return None


def get_equipment_status(equipment):
    if len(bookings) == 0:
        return "Available"
    for booking in bookings:
        if booking.equipment == equipment:
            return "Booked until " + booking.end_date + \
                   " (by " + booking.student.full_name() + ")"
    return "Available"


def record_booking():
    print("\nRecord Booking")

    if len(students) == 0:
        print("No students in the system. Please add a student first.")
        return

    if len(equipment_list) == 0:
        print("No equipment in the system. Please add equipment first.")
        return

    # Pick student
    first_name = input("Enter student first name: ").strip()
    last_name  = input("Enter student last name: ").strip()
    student = find_student(first_name, last_name)

    if student is None:
        print("Student not found.")
        return

    # Pick equipment
    print("\nAvailable equipment:")
    for item in equipment_list:
        print("  - " + item.name + " [" + get_equipment_status(item) + "]")

    equipment_name = input("\nEnter equipment name: ").strip()
    equipment = find_equipment(equipment_name)

    if equipment is None:
        print("Equipment not found.")
        return

    # Dates
    start_date = input("Enter start date (YYYY-MM-DD): ").strip()
    if not is_valid_date(start_date):
        print("Invalid start date.")
        return

    end_date = input("Enter end date (YYYY-MM-DD): ").strip()
    if not is_valid_date(end_date):
        print("Invalid end date.")
        return

    if end_date < start_date:
        print("End date cannot be before start date.")
        return

    # Check if equipment is already booked
    conflict = is_equipment_booked_on_dates(equipment, start_date, end_date)
    if conflict is not None:
        print("Equipment is already booked.")
        return

    new_booking = Booking(student, equipment, start_date, end_date)
    bookings.append(new_booking)
    print("Booking recorded successfully.")
    print("  Student:   " + student.full_name())
    print("  Equipment: " + equipment.name)
    print("  From:      " + start_date)
    print("  Until:     " + end_date)


def view_bookings():
    print("\nAll Bookings")
    if len(bookings) == 0:
        print("No bookings recorded yet.")
        return
    count = 1
    for booking in bookings:
        print("\nBooking " + str(count))
        print("  Student:   " + booking.student.full_name())
        print("  Equipment: " + booking.equipment.name)
        print("  From:      " + booking.start_date)
        print("  Until:     " + booking.end_date)
        count += 1


def cancel_booking():
    print("\nCancel Booking")

    if len(bookings) == 0:
        print("No bookings to cancel.")
        return

    view_bookings()

    booking_number = input("\nEnter booking number to cancel: ").strip()

    if not booking_number.isdigit():
        print("Please enter a valid number.")
        return

    index = int(booking_number) - 1

    if index < 0 or index >= len(bookings):
        print("Booking number not found.")
        return

    booking = bookings[index]
    print("Cancelled booking: " + booking.student.full_name() +
          " / " + booking.equipment.name + " / " + booking.start_date +
          " - " + booking.end_date)
    bookings.pop(index)


# Search Functions

def search_by_student():
    print("\nSearch by Student")

    first_name = input("Enter student first name: ").strip()
    last_name  = input("Enter student last name: ").strip()
    student = find_student(first_name, last_name)

    if student is None:
        print("Student not found.")
        return

    found = False
    for booking in bookings:
        if booking.student == student:
            print("\n  Equipment: " + booking.equipment.name)
            print("  From:      " + booking.start_date)
            print("  Until:     " + booking.end_date)
            found = True

    if not found:
        print(student.full_name() + " has no current bookings.")


def search_by_equipment():
    print("\nSearch by Equipment")

    name = input("Enter equipment name: ").strip()
    equipment = find_equipment(name)

    if equipment is None:
        print("Equipment not found.")
        return

    status = get_equipment_status(equipment)
    print("\nEquipment: " + equipment.name)
    print("Status:    " + status)


# Main Menu

def show_menu():
    print("\nBright Minds Academy Equipment Booking System")
    print("  Students:")
    print("    1. Add student")
    print("    2. Remove student")
    print("    3. View all students")
    print("  Equipment:")
    print("    4. Add equipment")
    print("    5. Remove equipment")
    print("    6. View all equipment")
    print("  Bookings:")
    print("    7. Record a booking")
    print("    8. View all bookings")
    print("    9. Cancel a booking")
    print("  Search:")
    print("   10. Search by student")
    print("   11. Search by equipment (status)")
    print("    0. Exit")


def run_program():
    running = True
    while running:
        show_menu()
        choice = input("\nChoose an option (0-11): ").strip()

        if choice == "1":
            add_student()
        elif choice == "2":
            remove_student()
        elif choice == "3":
            view_students()
        elif choice == "4":
            add_equipment()
        elif choice == "5":
            remove_equipment()
        elif choice == "6":
            view_equipment()
        elif choice == "7":
            record_booking()
        elif choice == "8":
            view_bookings()
        elif choice == "9":
            cancel_booking()
        elif choice == "10":
            search_by_student()
        elif choice == "11":
            search_by_equipment()
        elif choice == "0":
            print("Thank you for using the system. Goodbye.")
            running = False
        else:
            print("Invalid option. Please enter a number from 0 to 11.")


run_program()
