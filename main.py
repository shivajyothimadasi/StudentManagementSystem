from mysql.connector import IntegrityError, Error
from database import mydb

def get_number(message, conversion):
    while True:
        try:
            value = conversion(input(message))
            return value
        except ValueError:
            print("Invalid input! Please enter a valid number.")

def validate_cgpa(cgpa):
    return 0 <= cgpa <= 10

def add_student():
    student_id = get_number("Enter student ID: ", int)
    name = input("Enter student name: ")
    age = get_number("Enter age: ", int)
    branch = input("Enter branch: ")
    cgpa = get_number("Enter CGPA: ", float)

    if age <= 0:
        print("Age must be positive!")
        return

    if not validate_cgpa(cgpa):
        print("CGPA must be between 0 and 10!")
        return
    
    mycursor = mydb.cursor()

    try:
        query = """
        INSERT INTO students
        (student_id, name, age, branch, cgpa)
        VALUES (%s, %s, %s, %s, %s)
        """

        values = (student_id, name, age, branch, cgpa)

        mycursor.execute(query, values)
        mydb.commit()

        print("Student added successfully!")

    except IntegrityError:
        print("Student ID already exists!")

    except Error as e:
        mydb.rollback()
        print("Database error:", e)

    finally:
        mycursor.close()


def view_students():
    mycursor = mydb.cursor()
    query = "SELECT * FROM students"
    mycursor.execute(query)
    records = mycursor.fetchall()
    for student in records:
        print(student)



def search_student():
    student_id = int(input("Enter student id: "))
    mycursor = mydb.cursor()
    query = "SELECT student_id FROM students WHERE student_id = %s"
    mycursor.execute(query, (student_id,))
    records = mycursor.fetchone()
    if records:
        print("Student found!")
        print(records)
    else:
        print("Student not found!")


def update_student():
    student_id = int(input("Enter Student ID: "))
    new_cgpa = get_number("Enter New CGPA: ", float)

    if not validate_cgpa(new_cgpa):
        print("CGPA must be between 0 and 10!")
        return

    mycursor = mydb.cursor()

    query = """
    UPDATE students
    SET cgpa = %s
    WHERE student_id = %s
    """

    values = (new_cgpa, student_id)

    mycursor.execute(query, values)
    mydb.commit()

    if mycursor.rowcount > 0:
        print("Student updated successfully!")
    else:
        print("Student not found!")

    mycursor.close()



def delete_student():
    student_id = int(input("Enter Student ID to delete: "))

    mycursor = mydb.cursor()

    query = "DELETE FROM students WHERE student_id = %s"

    values = (student_id,)

    mycursor.execute(query, values)
    mydb.commit()

    if mycursor.rowcount > 0:
        print("Student deleted successfully!")
    else:
        print("Student not found!")

    mycursor.close()




def main_menu():
    while True:
        print("\n===== STUDENT MANAGEMENT SYSTEM =====")
        print("1. Add Student")
        print("2. View Students")
        print("3. Search Student")
        print("4. Update Student")
        print("5. Delete Student")
        print("6. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_student()

        elif choice == "2":
            view_students()

        elif choice == "3":
            search_student()

        elif choice == "4":
            update_student()

        elif choice == "5":
            delete_student()

        elif choice == "6":
            print("Thank you for using Student Management System!")

            mydb.close()
            print("Database connection closed.")

            break

        else:
            print("Invalid choice! Please try again.")


if __name__ == "__main__":
    main_menu()